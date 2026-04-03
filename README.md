# chat-application
This project is a real-time chat application built using Python that allows users to communicate instantly over a network, similar to messaging platforms like WhatsApp. The application uses a client-server architecture, where a central server handles message distribution and multiple clients can connect simultaneously to exchange messages.
The backend is developed using Flask along with Flask-SocketIO, which enables real-time, bidirectional communication between users. Messages sent by one user are instantly broadcast to all connected users without needing to refresh the page.

Features
🔗 Real-time messaging
👥 Multiple users support
📡 Works over local network (LAN)
🔔 Join/leave notifications
🧵 Multi-threaded communication
🐍 100% Python (no external UI or web technologies)
🧠 How It Works

This application uses a client-server architecture:

The server handles incoming connections and message broadcasting
Each client connects to the server and sends/receives messages

📁 Project Structure
chat_app/
│
├── server.py   # Handles connections and message broadcasting
└── client.py   # Connects to server and sends/receives messages

