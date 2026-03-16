# 🏥 Amazon Nova Healthcare Agent

![Architecture](architecture.png)

### Multimodal AI System for Clinical Triage and Medical Assistance

An AI-powered **multimodal healthcare assistant** built using **Amazon Nova foundation models**.

The system enables patients to interact with an intelligent AI doctor using **voice, medical images, health reports, and natural language**. It analyzes symptoms, retrieves WHO medical knowledge, performs clinical reasoning, detects emergencies, and automatically schedules doctor appointments.

Built for the **Amazon Nova AI Hackathon 2026**.

---

# 🌟 Core AI Features

## 🎙 Voice-Based Medical Consultation

Patients can describe symptoms using voice and interact with an AI doctor.

**AI Models Used**

- 🎤 Speech Recognition → **Groq Whisper**
- 🧠 Clinical Reasoning → **Amazon Nova Micro (Multilingual)**
- 🔊 Voice Output → **ElevenLabs**

Pipeline:

Patient Voice  
↓  
Speech-to-Text (Whisper Multilingual)  
↓  
Dynamic Prompt Builder  
↓  
**Amazon Nova Micro Medical Reasoning**  
↓  
Doctor Response  
↓  
Text-to-Speech Output (ElevenLabs)

This enables **natural conversational healthcare assistance**.

---

## 🌍 Multilingual Medical Support

The system supports **multiple languages**, allowing patients to interact with the AI doctor in their native language.

**AI Models Used**

- 🌐 Multilingual Speech Recognition → **Whisper**
- 🧠 Medical Reasoning → **Amazon Nova Micro (Multilingual)**

Pipeline:

Patient Speech (Any Language)  
↓  
Whisper Multilingual Speech Recognition  
↓  
Language Normalization  
↓  
**Amazon Nova Micro Reasoning**  
↓  
Doctor Response  

This enables healthcare support for **multilingual and underserved communities**.

---

## 🖼 Medical Image Analysis

Patients can upload medical images such as:

- Skin diseases  
- Fractures  
- Pneumonia scans  
- Other diagnostic images  

**AI Model Used**

🖼 **Amazon Nova Lite Vision**

The model analyzes medical images and generates:

- Possible diagnosis
- Medication suggestions
- Medical advice

Pipeline:

Medical Image  
↓  
**Amazon Nova Lite Vision Analysis**  
↓  
AI Medical Interpretation  
↓  
Clinical Recommendation

---

## 📚 WHO Medical Knowledge Retrieval (RAG)

The system integrates **WHO emergency medical guidelines** using Retrieval Augmented Generation.

**AI Models Used**

- 🔎 Embeddings → **Amazon Titan Embeddings**
- 🧠 Reasoning → **Amazon Nova Micro**

Pipeline:

User Query  
↓  
**Amazon Titan Embeddings**  
↓  
FAISS Vector Search  
↓  
WHO Medical Context  
↓  
**Amazon Nova Micro Reasoning**

This ensures responses are grounded in **trusted medical knowledge**.

---

## 🧬 Deep Learning Disease Detection

The system integrates trained **deep learning medical models** for diagnostic assistance.

Supported detection models:

- Brain Tumor Detection
- Pneumonia Detection
- Bone Fracture Detection
- Kidney Disease Detection

**Technologies Used**

- TensorFlow / Keras
- Medical Image CNN Models

These models assist the AI doctor in analyzing **medical scans and radiology images**.

---

## 🚨 Emergency Detection & Clinical Prioritization

The system automatically detects dangerous symptoms including:

- Severe chest pain
- Heavy bleeding
- Unconsciousness
- Breathing difficulty

**AI Model Used**

🧠 **Amazon Nova Micro**

Pipeline:

Patient Symptoms  
↓  
WHO Knowledge Context  
↓  
**Nova Micro Clinical Reasoning**  
↓  
Emergency Detection  
↓  
Patient Prioritization

---

## 📅 Automated Doctor Appointment Scheduling

If a patient requires medical consultation, the system automatically:

1. Identifies the required medical specialist
2. Finds available doctors
3. Books an appointment

Supported specialists:

- Cardiologist
- Neurologist
- Dermatologist
- Orthopedic Doctor
- General Physician

**Technologies Used**

- SQLAlchemy Database
- Doctor Scheduling Engine
- AI Clinical Routing

---

## 📧 Email Notification System

Once an appointment is booked, the system sends a confirmation email including:

- Doctor name
- Appointment time
- Hospital details
- Consultation instructions

**Technology Used**

📧 **SendGrid Email API**

---

## 📊 Health Report Analyzer & Dashboard

Patients can upload medical reports such as blood tests.

The system extracts key health indicators:

- Blood Pressure
- Blood Sugar
- Cholesterol

and generates a **patient health dashboard** showing trends and risks.

**Technologies Used**

- PyMuPDF
- AI Report Analyzer
- Health Analytics Dashboard

---

# 🏗 System Architecture

Voice Input  
↓  
Groq Whisper Speech Recognition  
↓  
Dynamic Prompt Builder  
↓  
WHO Knowledge RAG  
(Titan Embeddings + FAISS)  
↓  
**Amazon Nova Micro Reasoning Engine**  
↓  
Doctor Response  
↓  
ElevenLabs Voice Output  

Additional pipelines:

Medical Image  
↓  
**Amazon Nova Lite Vision**  
↓  
Diagnosis  

Health Report  
↓  
Report Analyzer  
↓  
Health Dashboard  

Doctor Agent  
↓  
Appointment Scheduler  
↓  
SQLAlchemy Database  
↓  
SendGrid Email Notification  

---

# 🤖 AI Models Used

| AI Component | Model |
|--------------|------|
Speech Recognition | Groq Whisper (Multilingual) |
Medical Reasoning | **Amazon Nova Micro** |
Medical Image Analysis | **Amazon Nova Lite Vision** |
Knowledge Retrieval | **Amazon Titan Embeddings** |
Voice Output | ElevenLabs |
Deep Learning Diagnostics | TensorFlow CNN Models |

---

# 🛠 Technologies Used

### AI / Machine Learning
- Amazon Bedrock
- Amazon Nova Micro
- Amazon Nova Lite
- Amazon Titan Embeddings
- TensorFlow / Keras

### Backend
- Python
- LangChain
- FAISS Vector Database
- SQLAlchemy ORM
- SQLite Database

### Voice & Communication
- Groq Whisper (Speech Recognition)
- ElevenLabs (Text-to-Speech)
- SendGrid (Email Notifications)

### Document Processing
- PyMuPDF
- Medical Report Parsing

### Frontend
- Gradio UI

### Deployment
- Docker
- Uvicorn Server

---

# ⚙ Running the Project

Clone the repository

```bash
git clone https://github.com/YOUR_REPO
cd amazon-nova-healthcare-agent