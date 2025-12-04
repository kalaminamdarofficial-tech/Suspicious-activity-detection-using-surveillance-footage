import tkinter as tk
from PIL import Image, ImageTk
from tkinter.filedialog import askopenfilename
import os
import shutil
import cv2
import numpy as np
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from tensorflow.keras.models import load_model


# Initialize Tkinter
root = tk.Tk()
root.state('zoomed')
root.title("Suspicious Activity Detection")

# Get Current Path
current_path = os.path.dirname(os.path.realpath(__file__))
basepath = os.path.join(current_path, "")

# Set background image
img = Image.open(os.path.join(basepath, "back5.jpg"))
w, h = root.winfo_screenwidth(), root.winfo_screenheight()
bg = img.resize((w, h))
bg_img = ImageTk.PhotoImage(bg)
bg_lbl = tk.Label(root, image=bg_img)
bg_lbl.place(x=0, y=0)

# Heading Label
heading = tk.Label(root, text="Suspicious Activity Detection", width=25, font=("Times New Roman", 45, 'bold'), bg="#192841", fg="white")
heading.place(x=240, y=0)

# Global Video Label
video_label = tk.Label(root)
video_label.place(x=600, y=200)

# Create Folder Function
def create_folder(FolderN):
    dst = os.path.join(os.getcwd(), FolderN)
    if not os.path.exists(dst):
        os.makedirs(dst)
    else:
        shutil.rmtree(dst, ignore_errors=True)
        os.makedirs(dst)

# Close Application
def CLOSE():
    root.destroy()

# Send Email Alert Function
def send_email_alert(subject, message):
    sender_email = "kalaminamdar1121@gmail.com"  # Replace with your email
    receiver_email = "kalaminamdar1121@gmail.com"  # Replace with recipient email
    password = os.getenv("ejkuoplgn")  # Store password in an environment variable

    if not password:
        print("Error: Email password not set in environment variables!")
        return

    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = receiver_email
    msg['Subject'] = subject
    msg.attach(MIMEText(message, 'plain'))

    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(sender_email, password)
        server.sendmail(sender_email, receiver_email, msg.as_string())
        print("Email alert sent successfully!")
        server.quit()
    except Exception as e:
        print("Failed to send email alert:", e)

# Video Verification
def Video_Verify():
    fileName = askopenfilename(title='Select video', filetypes=[("MP4 files", "*.mp4")])
    if not fileName:
        print("No file selected!")
        return

    if not fileName.lower().endswith(".mp4"):
        print("Select a valid video file!")
        return

    show_FDD_video(fileName)
    send_email_alert("Suspicious Activity Detected", "Suspicious activity has been detected. Please check the video.")

# Show Video with Detection
def show_FDD_video(video_path):
    img_cols, img_rows = 64, 64
    model_path = os.path.join(current_path, "abnormalevent.h5")

    if not os.path.exists(model_path):
        print("Error: Model file not found at", model_path)
        return

    model = load_model(model_path)
    video = cv2.VideoCapture(video_path)

    def show_frame():
        ret, frame = video.read()
        if not ret:
            video.release()
            return

        # Process Frame for Model
        img = cv2.resize(frame, (img_cols, img_rows))
        img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        img = np.expand_dims(img, axis=0).astype('float32') / 255
        img = np.expand_dims(img, axis=-1)  # Ensure proper shape (1, 64, 64, 1)

        # Make Prediction
        prediction = model.predict(img)
        label = "Accident" if prediction[0][0] < 0.5 else "No Event"
        color = (0, 0, 255) if label == "Accident" else (0, 255, 0)

        frame = cv2.putText(frame, label, (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)

        # Convert to Tkinter Image
        img = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        imgtk = ImageTk.PhotoImage(image=img)
        video_label.config(image=imgtk)
        video_label.image = imgtk
        video_label.after(10, show_frame)  # Loop the function

    show_frame()

# GUI Buttons
button5 = tk.Button(root, command=Video_Verify, text="Suspicious Activity Detection", width=20, font=("Times new roman", 25, "bold"), bg="cyan", fg="black")
button5.place(x=100, y=150)

close = tk.Button(root, command=CLOSE, text="Exit", width=20, font=("Times new roman", 25, "bold"), bg="red", fg="white")
close.place(x=100, y=300)

root.mainloop()import tkinter as tk
from PIL import Image, ImageTk
from tkinter.filedialog import askopenfilename
import os
import shutil
import cv2
import numpy as np
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from tensorflow.keras.models import load_model

# Initialize Tkinter
root = tk.Tk()
root.state('zoomed')
root.title("Suspicious Activity Detection")

# Get Current Path
current_path = os.path.dirname(os.path.realpath(__file__))
basepath = os.path.join(current_path, "")

# Set background image
img = Image.open(os.path.join(basepath, "back5.jpg"))
w, h = root.winfo_screenwidth(), root.winfo_screenheight()
bg = img.resize((w, h))
bg_img = ImageTk.PhotoImage(bg)
bg_lbl = tk.Label(root, image=bg_img)
bg_lbl.place(x=0, y=0)

# Heading Label
heading = tk.Label(root, text="Suspicious Activity Detection", width=25, font=("Times New Roman", 45, 'bold'), bg="#192841", fg="white")
heading.place(x=240, y=0)

# Global Video Label
video_label = tk.Label(root)
video_label.place(x=600, y=200)

# Create Folder Function
def create_folder(FolderN):
    dst = os.path.join(os.getcwd(), FolderN)
    if not os.path.exists(dst):
        os.makedirs(dst)
    else:
        shutil.rmtree(dst, ignore_errors=True)
        os.makedirs(dst)

# Close Application
def CLOSE():
    root.destroy()

# Send Email Alert Function
def send_email_alert(subject, message):
    sender_email = "kalaminamdar1121@gmail.com"  # Replace with your email
    receiver_email = "kalaminamdar1121@gmail.com"  # Replace with recipient email
    password = os.getenv("ejkuoplgn")  # Store password in an environment variable

    if not password:
        print("Error: Email password not set in environment variables!")
        return

    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = receiver_email
    msg['Subject'] = subject
    msg.attach(MIMEText(message, 'plain'))

    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(sender_email, password)
        server.sendmail(sender_email, receiver_email, msg.as_string())
        print("Email alert sent successfully!")
        server.quit()
    except Exception as e:
        print("Failed to send email alert:", e)

# Video Verification
def Video_Verify():
    fileName = askopenfilename(title='Select video', filetypes=[("MP4 files", "*.mp4")])
    if not fileName:
        print("No file selected!")
        return

    if not fileName.lower().endswith(".mp4"):
        print("Select a valid video file!")
        return

    show_FDD_video(fileName)
    send_email_alert("Suspicious Activity Detected", "Suspicious activity has been detected. Please check the video.")

# Show Video with Detection
def show_FDD_video(video_path):
    img_cols, img_rows = 64, 64
    model_path = os.path.join(current_path, "abnormalevent.h5")

    if not os.path.exists(model_path):
        print("Error: Model file not found at", model_path)
        return

    model = load_model(model_path)
    video = cv2.VideoCapture(video_path)

    def show_frame():
        ret, frame = video.read()
        if not ret:
            video.release()
            return

        # Process Frame for Model
        img = cv2.resize(frame, (img_cols, img_rows))
        img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        img = np.expand_dims(img, axis=0).astype('float32') / 255
        img = np.expand_dims(img, axis=-1)  # Ensure proper shape (1, 64, 64, 1)

        # Make Prediction
        prediction = model.predict(img)
        label = "Accident" if prediction[0][0] < 0.5 else "No Event"
        color = (0, 0, 255) if label == "Accident" else (0, 255, 0)

        frame = cv2.putText(frame, label, (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)

        # Convert to Tkinter Image
        img = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        imgtk = ImageTk.PhotoImage(image=img)
        video_label.config(image=imgtk)
        video_label.image = imgtk
        video_label.after(10, show_frame)  # Loop the function

    show_frame()

# GUI Buttons
button5 = tk.Button(root, command=Video_Verify, text="Suspicious Activity Detection", width=20, font=("Times new roman", 25, "bold"), bg="cyan", fg="black")
button5.place(x=100, y=150)

close = tk.Button(root, command=CLOSE, text="Exit", width=20, font=("Times new roman", 25, "bold"), bg="red", fg="white")
close.place(x=100, y=300)

root.mainloop()