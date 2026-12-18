#include <ESP32Servo.h>
#include <NimBLEDevice.h>

// ============================================================================
// Rotary_Gripper_EE — ESP32-S3 BLE 四舵机末端执行器优化固件 (v1.3.0)
// 新增特性：
//   1. 蓝牙断连自动停止连续旋转舵机（防线缆缠绕拉断）
//   2. 连续旋转 10 秒安全看门狗自动停转（WRIST_ROTATE_MAX_MS）
//   3. 支持比例开合指令 G<0~100> 与任意腕部摆动角度 W<0~180>
//   4. 100% 向下兼容原协议：0/00, 360, -360, S/s, 1, 2, 3
// ============================================================================

Servo clawLeft, clawRight, wristRotate, wristSwing;

#define CLAW_LEFT_PIN    47
#define CLAW_RIGHT_PIN   41
#define WRIST_ROTATE_PIN  3
#define WRIST_SWING_PIN   2

const int LEFT_OPEN   = 35;
const int LEFT_CLOSE  = 120;
const int RIGHT_OPEN  = 140;
const int RIGHT_CLOSE = 60;

const int ROTATE_STOP_US = 1500;
const int ROTATE_CW_US   = 1700;
const int ROTATE_CCW_US  = 1300;
const unsigned long WRIST_ROTATE_MAX_MS = 10000UL;  // 连续旋转最长安全时长 10s

bool clawClosed = false;
bool bleConnected = false;
bool wristRotating = false;
unsigned long wristRotateStartMs = 0;

// BLE Nordic UART Service UUID
#define SERVICE_UUID           "6E400001-B5A3-F393-E0A9-E50E24DCCA9E"
#define CHARACTERISTIC_RX_UUID "6E400002-B5A3-F393-E0A9-E50E24DCCA9E"
#define CHARACTERISTIC_TX_UUID "6E400003-B5A3-F393-E0A9-E50E24DCCA9E"

NimBLECharacteristic* pTxCharacteristic = nullptr;

static void stopWristRotation(const char* reason) {
  wristRotate.writeMicroseconds(ROTATE_STOP_US);
  wristRotating = false;
  Serial.print("🛑 腕部停止: ");
  Serial.println(reason);
}

static void setClawPercent(int openPct) {
  openPct = constrain(openPct, 0, 100);
  int leftDeg  = map(openPct, 0, 100, LEFT_CLOSE, LEFT_OPEN);
  int rightDeg = map(openPct, 0, 100, RIGHT_CLOSE, RIGHT_OPEN);
  clawLeft.write(leftDeg);
  clawRight.write(rightDeg);
  clawClosed = (openPct < 50);
}

class MyCallbacks : public NimBLECharacteristicCallbacks {
  void onWrite(NimBLECharacteristic* pCharacteristic) {
    std::string rxValue = pCharacteristic->getValue();
    if (rxValue.empty()) return;

    String cmd = String(rxValue.c_str());
    cmd.trim();
    Serial.print("🧭 收到 BLE 指令: ");
    Serial.println(cmd);

    if (cmd == "0" || cmd == "00") {
      clawClosed = !clawClosed;
      setClawPercent(clawClosed ? 0 : 100);
      pTxCharacteristic->setValue(clawClosed ? "claw_closed" : "claw_open");
    } else if (cmd.startsWith("G") || cmd.startsWith("g")) {
      int pct = constrain(cmd.substring(1).toInt(), 0, 100);
      setClawPercent(pct);
      String ack = "claw_pct:" + String(pct);
      pTxCharacteristic->setValue(ack.c_str());
    } else if (cmd == "360") {
      wristRotate.writeMicroseconds(ROTATE_CW_US);
      wristRotating = true;
      wristRotateStartMs = millis();
      pTxCharacteristic->setValue("rotate_cw");
    } else if (cmd == "-360") {
      wristRotate.writeMicroseconds(ROTATE_CCW_US);
      wristRotating = true;
      wristRotateStartMs = millis();
      pTxCharacteristic->setValue("rotate_ccw");
    } else if (cmd == "S" || cmd == "s") {
      stopWristRotation("command");
      pTxCharacteristic->setValue("stop");
    } else if (cmd == "1") {
      wristSwing.write(0);
      pTxCharacteristic->setValue("swing_0");
    } else if (cmd == "2") {
      wristSwing.write(90);
      pTxCharacteristic->setValue("swing_90");
    } else if (cmd == "3") {
      wristSwing.write(180);
      pTxCharacteristic->setValue("swing_180");
    } else if (cmd.startsWith("W") || cmd.startsWith("w")) {
      int deg = constrain(cmd.substring(1).toInt(), 0, 180);
      wristSwing.write(deg);
      String ack = "swing:" + String(deg);
      pTxCharacteristic->setValue(ack.c_str());
    } else {
      Serial.println("⚠️ 未识别指令（支持 0/00, G0~100, 360, -360, S, 1/2/3, W0~180）");
      pTxCharacteristic->setValue("unknown");
    }

    pTxCharacteristic->notify();
  }
};

class MyServerCallbacks : public NimBLEServerCallbacks {
  void onConnect(NimBLEServer* pServer) {
    bleConnected = true;
    Serial.println("✅ BLE 客户端已连接");
  }
  void onDisconnect(NimBLEServer* pServer) {
    bleConnected = false;
    if (wristRotating) {
      stopWristRotation("ble_disconnect_failsafe");
    }
    Serial.println("❌ BLE 断开，已触发旋转保护停机并重新广播...");
    NimBLEDevice::startAdvertising();
  }
};

void setup() {
  Serial.begin(115200);
  Serial.println("\n=== Rotary_Gripper_EE ESP32-S3 BLE 控制启动 (v1.3.0) ===");

  clawLeft.attach(CLAW_LEFT_PIN);
  clawRight.attach(CLAW_RIGHT_PIN);
  wristRotate.attach(WRIST_ROTATE_PIN);
  wristSwing.attach(WRIST_SWING_PIN);

  setClawPercent(100);
  wristRotate.writeMicroseconds(ROTATE_STOP_US);
  wristSwing.write(90);
  Serial.println("✅ 4 路舵机初始化完成（夹爪张开，腕部居中停止）");

  NimBLEDevice::init("ESP32_Servo_Control");
  NimBLEServer* pServer = NimBLEDevice::createServer();
  pServer->setCallbacks(new MyServerCallbacks());

  NimBLEService* pService = pServer->createService(SERVICE_UUID);
  pTxCharacteristic = pService->createCharacteristic(
      CHARACTERISTIC_TX_UUID,
      NIMBLE_PROPERTY::NOTIFY
  );
  NimBLECharacteristic* pRxCharacteristic = pService->createCharacteristic(
      CHARACTERISTIC_RX_UUID,
      NIMBLE_PROPERTY::WRITE | NIMBLE_PROPERTY::WRITE_NR
  );
  pRxCharacteristic->setCallbacks(new MyCallbacks());
  pService->start();

  NimBLEAdvertising* pAdvertising = NimBLEDevice::getAdvertising();
  pAdvertising->addServiceUUID(SERVICE_UUID);
  pAdvertising->setName("ESP32_Servo_Control");
  pAdvertising->start();

  Serial.println("📡 BLE 广播中: ESP32_Servo_Control");
}

void loop() {
  // 非阻塞连续旋转安全看门狗（防止长时间旋转拧断线缆）
  if (wristRotating && (millis() - wristRotateStartMs >= WRIST_ROTATE_MAX_MS)) {
    stopWristRotation("watchdog_timeout");
    if (bleConnected && pTxCharacteristic) {
      pTxCharacteristic->setValue("stop_timeout");
      pTxCharacteristic->notify();
    }
  }
  delay(10);
}
