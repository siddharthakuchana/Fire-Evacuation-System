#include <WiFi.h>
#include <PubSubClient.h>
#include <ArduinoJson.h>

const char* ssid = "YOUR_WIFI";
const char* password = "YOUR_PASSWORD";
const char* mqttServer = "YOUR_PC_IP";

WiFiClient espClient;
PubSubClient client(espClient);

// Pin Definitions
#define GREEN_LED 25
#define YELLOW_LED 26
#define BLUE_LED 27
#define RED_LED 14
#define BUZZER 12

void setup() {
  Serial.begin(115200);

  pinMode(GREEN_LED, OUTPUT);
  pinMode(YELLOW_LED, OUTPUT);
  pinMode(BLUE_LED, OUTPUT);
  pinMode(RED_LED, OUTPUT);
  pinMode(BUZZER, OUTPUT);

  // Initial state: All LEDs OFF
  digitalWrite(GREEN_LED, LOW);
  digitalWrite(YELLOW_LED, LOW);
  digitalWrite(BLUE_LED, LOW);
  digitalWrite(RED_LED, LOW);

  WiFi.begin(ssid, password);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println("\nWiFi connected");

  client.setServer(mqttServer, 1883);
  client.setCallback(callback);
}

void reconnect() {
  // We do not block here indefinitely to allow fail-safe mode execution
  if (!client.connected()) {
    Serial.print("Attempting MQTT connection...");
    if (client.connect("Master_Node")) {
      Serial.println("connected");
      client.subscribe("fire/guidance");
    } else {
      Serial.print("failed, rc=");
      Serial.print(client.state());
      Serial.println(" try again later");
    }
  }
}

void callback(char* topic, byte* payload, unsigned int length) {
  String message;
  for (int i = 0; i < length; i++) {
    message += (char)payload[i];
  }
  
  // Expecting JSON: {"direction": "LEFT", "hazard": 65.5, "no_path": false}
  StaticJsonDocument<200> doc;
  DeserializationError error = deserializeJson(doc, message);

  if (error) {
    Serial.println("Failed to parse MQTT message");
    return;
  }

  String direction = doc["direction"].as<String>();
  float hazard = doc["hazard"];
  bool noPath = doc["no_path"];

  // Reset all LEDs
  digitalWrite(GREEN_LED, LOW);
  digitalWrite(YELLOW_LED, LOW);
  digitalWrite(BLUE_LED, LOW);
  digitalWrite(RED_LED, LOW);

  if (noPath) {
    digitalWrite(RED_LED, HIGH);
  } else {
    if (direction == "LEFT") digitalWrite(YELLOW_LED, HIGH);
    else if (direction == "RIGHT") digitalWrite(BLUE_LED, HIGH);
    else if (direction == "STRAIGHT") digitalWrite(GREEN_LED, HIGH);
    else if (direction == "STOP") digitalWrite(RED_LED, HIGH);
  }

  // Buzzer logic
  if (hazard > 60) {
    tone(BUZZER, 1000);
  } else {
    noTone(BUZZER);
  }
}

void loop() {
  if (!client.connected()) {
    // Fail-safe Mode
    digitalWrite(GREEN_LED, LOW);
    digitalWrite(YELLOW_LED, LOW);
    digitalWrite(BLUE_LED, LOW);
    digitalWrite(RED_LED, HIGH);
    tone(BUZZER, 1500);

    Serial.println("Communication Lost - Fail-safe active");
    
    reconnect();
    delay(2000); // Wait before retrying
  } else {
    client.loop();
  }
}
