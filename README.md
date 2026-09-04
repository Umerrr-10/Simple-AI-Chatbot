# 🤖 Simple AI Chatbot

[Live Demo](https://simple-ai-chatbot-1-psva.onrender.com/)
[GitHub Repository](https://github.com/Umerrr-10/Simple-AI-Chatbot)

---

## 📌 Overview

A simple and interactive **AI powered chatbot web application** developed as part of a company interview task. The system provides an admin chat interface that allows authorized users to manage user information through natural language commands.

Instead of using traditional forms, the admin can simply type commands such as adding, removing, updating, or viewing users, and the system processes the request automatically.

---

## ✨ Features

* 💬 **Natural Language Chat Interface** for managing users
* 🔐 **Admin Email Authentication** with automatic login access
* ➕ **Add Users** through natural chat commands
* 🗑️ **Remove Users** using their email address
* ✏️ **Update User Information** such as name, phone, and city
* 👥 **View User List** directly through chat
* 🗄️ **SQLite Database** for storing admin and user information
* 🌐 **Web Based Interface** built with Flask
* 📱 **Simple and Easy to Use** interface
* 🚀 **Live Deployment** available for testing

---

## 💬 Supported Commands

The chatbot understands commands such as:

```text
Add the user "john.smith@xyz.com" with phone number "+92332"
```

```text
Remove the user "john.smith@xyz.com"
```

```text
Update Samantha's city to Cordoba
```

```text
Show all users
```

The system extracts relevant information from the user's message and performs the requested database operation.

---

## 🛠️ Built With

| Technology              | Purpose                          |
| ----------------------- | -------------------------------- |
| **Python**              | Core application logic           |
| **Flask**               | Web application framework        |
| **SQLite**              | User and admin database          |
| **HTML5**               | Web interface structure          |
| **CSS3**                | Interface styling                |
| **JavaScript**          | Chat interface interaction       |
| **Regular Expressions** | Natural language command parsing |
| **Gunicorn**            | Production application server    |
| **Render**              | Cloud deployment                 |

---

## 🧠 How It Works

1. The admin opens the chatbot.
2. The admin enters their authorized email.
3. The system verifies the email against the admin database.
4. After successful authentication, the chatbot interface becomes available.
5. The admin enters a natural language command.
6. The application identifies the requested operation.
7. Relevant information such as email, name, phone, or city is extracted.
8. The requested operation is performed on the SQLite database.
9. The chatbot returns a confirmation or appropriate response.

---

## 📁 Project Structure

```text
Simple-AI-Chatbot/
│
├── templates/
│   ├── login.html
│   └── chat.html
│
├── app.py
├── database.db
├── requirements.txt
└── README.md
```

---

## 🚀 Deployment

The application is deployed using **Render**.

### Local Setup

Clone the repository:

```bash
git clone https://github.com/Umerrr-10/Simple-AI-Chatbot.git
```

Move into the project directory:

```bash
cd Simple-AI-Chatbot
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python app.py
```

The application will then be available locally through the Flask development server.

### Production Deployment

The application uses Gunicorn as the production server.

**Build Command:**

```text
pip install -r requirements.txt
```

**Start Command:**

```text
gunicorn app:app
```

---

## 🔑 Admin Access

For the interview demonstration, an authorized admin email is configured in the database.

```text
admin@example.com
```

After entering the authorized email, the user can access the chatbot interface.

---

## 📊 Database

The application uses SQLite with two main tables:

### Admins

Stores authorized administrator email addresses.

### Users

Stores:

```text
ID
Name
Email
Phone
City
```

The chatbot performs database operations based on the commands entered by the admin.

---

## 🎯 Interview Task

This project was developed specifically as part of a **company technical interview task** to demonstrate practical skills in:

* Python development
* Flask web development
* Database management
* Natural language command processing
* Backend logic
* User authentication
* API based communication
* Web application deployment
* Problem solving

---

## 👨‍💻 Developer

**Muhammad Umer**

BS Artificial Intelligence student and aspiring AI/ML Engineer with interests in:

* Artificial Intelligence
* Machine Learning
* Data Analytics
* Natural Language Processing
* AI powered applications
* Web based AI systems

---

## 📬 Contact

| Platform      | Link                                                                 |
| ------------- | -------------------------------------------------------------------- |
| **GitHub**    | [Umerrr-10](https://github.com/Umerrr-10)                            |
| **LinkedIn**  | [Muhammad Umer](https://www.linkedin.com/in/muhammad-umer-7761572b2) |
| **Portfolio** | [My Portfolio](https://umerrr-10.github.io/My-Portfolio/)            |

---

## 📄 License

This project is available for educational and demonstration purposes.

---

> *"Building practical AI solutions through continuous learning and experimentation."*
>
> — Muhammad Umer
