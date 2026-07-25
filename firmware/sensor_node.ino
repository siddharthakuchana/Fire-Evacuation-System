#include <WiFi.h>
#include <PubSubClient.h>
#include <ArduinoJson.h>

const char* ssid = "YOUR_WIFI";
const char* password = "YOUR_PASSWORD";
const char* mqttServer = "YOUR_PC_IP";

WiFiClient espClient;
PubSubClient client(espClient);

void reconnect() {
  while (!client.connected()) {
    Serial.print("Attempting MQTT connection...");
    if (client.connect("Node_A")) {
      Serial.println("connected");
    } else {
      Serial.print("failed, rc=");
      Serial.print(client.state());
      Serial.println(" try again in 5 seconds");
      delay(5000);
    }
  }
}

void setup() {
  Serial.begin(115200);

  WiFi.begin(ssid, password);
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println("\nWiFi connected");

  client.setServer(mqttServer, 1883);
}

void loop() {
  if (!client.connected()) {
      reconnect();
  }

  client.loop();

  StaticJsonDocument<200> doc;

  doc["node"] = "Node_A";
  doc["temperature"] = random(20,100);
  doc["smoke"] = random(0,100);
  doc["flame"] = random(0,2);

  char buffer[256];
  serializeJson(doc, buffer);

  client.publish("fire/sensor", buffer);
  Serial.print("Published: ");
  Serial.println(buffer);

  delay(2000);
}
