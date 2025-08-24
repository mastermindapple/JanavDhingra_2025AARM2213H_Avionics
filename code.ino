#define fsrpin A0
#define led1 2
#define led2 3
#define led3 4
#define led4 5
#define led5 6
#define led6 7
int nextReading;
int pressure;

int state = 0; //0 is descending, 1 is ascending, 2 is apogee

const int buzzer = 9;//defining buzzer digital pin

int fsrreading; // for detecting change in pressure
int prevReading = 0; //for detecting change in pressure


void setup() {
 
  Serial.begin(9600);
  
  pinMode(led1, OUTPUT);
  pinMode(led2, OUTPUT);
  pinMode(led3, OUTPUT);
  pinMode(led4, OUTPUT);
  pinMode(led5, OUTPUT);
  pinMode(led6, OUTPUT);
  
  pinMode(A0, INPUT);
  pinMode(buzzer, OUTPUT);
  
  
  
  
}
void loop() {
  
  nextReading = analogRead(fsrpin);
    
  
  
  fsrreading = analogRead(fsrpin);
  
  pressure = fsrreading/0.01;
  
  Serial.println(fsrreading);
  
  if (fsrreading > 200) {
    digitalWrite(led1, HIGH);
    
  }
  else digitalWrite(led1, LOW);
  if (fsrreading > 450) {
    digitalWrite(led2, HIGH);
    
  }
  else digitalWrite(led2, LOW);
  if (fsrreading > 550) {
    digitalWrite(led3, HIGH);
  }
  else digitalWrite(led3, LOW);
  if (fsrreading > 650) {
    digitalWrite(led4, HIGH);
  }
  else digitalWrite(led4, LOW);
  if (fsrreading > 800) {
    digitalWrite(led5, HIGH);
  }
  else digitalWrite(led5, LOW);
  if (fsrreading > 900) {
    digitalWrite(led6, HIGH);
  }
  else digitalWrite(led6, LOW);
  
  
  if(prevReading < nextReading){
    state = 0;
    Serial.println("Descending");
    noTone(buzzer);
  }
  else if(prevReading > nextReading){
   	state = 1; 
    Serial.println("Ascending");
    noTone(buzzer);
  }
  else if(prevReading == nextReading){
   state = 2; 
   Serial.println("Apogee");
   tone(buzzer, 100, 1000);
  }
  Serial.println(state);
  prevReading = nextReading;// to detect change in pressure
}