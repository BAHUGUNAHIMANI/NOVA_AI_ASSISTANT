# Nova AI: A Voice-Interactive Research Assistant 🎙️
Developed as part of my MSc IT studies at Kumaun University, Nova is a virtual assistant designed for desktop automation and Human-Computer Interaction (HCI).

### 🚀 Technical Highlights
- **Multi-threaded GUI:** Utilizes PyQt5 signals to manage background voice recognition and UI updates concurrently.
- **Secure Authentication:** Integrated voice-command password protection for system shutdown.
- **Natural Language Processing:** Built with Python's SpeechRecognition and PyTTSX3 libraries.

### 🔬 Research Interest
This project explores the integration of AI tools in daily academic workflows, particularly focused on automating information retrieval via Wikipedia and Python automation.

## Research Context

Nova AI explores a core challenge in real-time AI systems: 
maintaining statistical and computational reliability under 
continuous, noisy sensory input. The multi-threaded signal-slot 
architecture ensures concurrent voice recognition and UI rendering 
remain stable without race conditions — a practical exercise in 
designing systems that must perform robustly outside idealized 
conditions.

**Key technical challenges addressed:**
- Concurrent processing: background voice thread + UI thread 
  synchronized via PyQt5 signals
- Real-time responsiveness: sub-second response to voice commands
- Noise robustness: reliable recognition under ambient noise conditions
