from tkinter import *
from tkinter import ttk, messagebox, filedialog
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase
from email import encoders
import os


# ---------- EMAIL SENDER FUNCTION ----------
def send_email():
    sender_email = sender_entry.get()
    sender_password = password_entry.get()
    receiver_email = receiver_entry.get()
    subject = subject_entry.get()
    message_body = body_text.get("1.0", END)
    attachment_path = attachment_var.get()

    # Validation
    if not all([sender_email, sender_password, receiver_email, subject, message_body.strip()]):
        messagebox.showwarning("Validation Error", "All fields are required!")
        return

    try:
        msg = MIMEMultipart()
        msg["From"] = sender_email
        msg["To"] = receiver_email
        msg["Subject"] = subject
        msg.attach(MIMEText(message_body, "plain"))

        # ---------- ATTACH FILE IF SELECTED ----------
        if attachment_path and os.path.exists(attachment_path):
            try:
                with open(attachment_path, "rb") as attachment:
                    part = MIMEBase("application", "octet-stream") #-- binary data generic Mime type
                    part.set_payload(attachment.read()) # actual data to be attached
                encoders.encode_base64(part)
                part.add_header(
                    "Content-Disposition",
                    f"attachment; filename={os.path.basename(attachment_path)}" # extract the location of file
                )
                msg.attach(part) # attach the mime page to actual email
            except Exception as e:
                messagebox.showwarning("Attachment Error", f"Could not attach file.\n{str(e)}")

        # ---------- SEND EMAIL ----------
        with smtplib.SMTP("smtp.gmail.com", 587) as server: # connects server to gmail where 587 → the port number for TLS (Transport Layer Security) — used for encrypted connections.
            server.starttls() #Upgrades the existing connection to a secure, encrypted TLS connection.
            server.login(sender_email, sender_password) # login to sender gmail id
            server.send_message(msg)

        messagebox.showinfo("Success", "Email sent successfully!")

    except Exception as e:
        messagebox.showerror("Error", f"Failed to send email.\n\n{str(e)}")


# ---------- FILE BROWSER ----------
def browse_file():
    file_path = filedialog.askopenfilename(  # open a file selection dialog box by browse option
        title="Select File to Attach",
        filetypes=[("All Files", "*.*")])  # can be of any type (pdf, image, docs)
    if file_path:
        attachment_var.set(file_path)
#attachment_var is a Tkinter StringVar() variable bound to the attachment entry box.
#set(file_path) updates that entry field to display the selected file’s full path — so the user can see which file they’ve chosen.

# ---------- UI SETUP ----------
root = Tk()
root.title("Email Automation Tool with Attachment")
root.geometry("520x650")
root.resizable(False, False)

style = ttk.Style()
style.configure("TLabel", font=("Segoe UI", 10))
style.configure("TButton", font=("Segoe UI", 11, "bold"))
style.configure("TEntry", padding=5, font=("Segoe UI", 10))

frame = ttk.Frame(root, padding=20)
frame.pack(fill=BOTH, expand=True)

# ---------- FORM FIELDS ----------
ttk.Label(frame, text="Sender Email:").grid(row=0, column=0, pady=10, sticky=W) #the sticky option controls how the widget aligns inside its grid cell
sender_entry = ttk.Entry(frame, width=40)
sender_entry.grid(row=0, column=1)

ttk.Label(frame, text="App Password:").grid(row=1, column=0, pady=10, sticky=W)
password_entry = ttk.Entry(frame, width=40, show="*")
password_entry.grid(row=1, column=1)

ttk.Label(frame, text="Receiver Email:").grid(row=2, column=0, pady=10, sticky=W)
receiver_entry = ttk.Entry(frame, width=40)
receiver_entry.grid(row=2, column=1)

ttk.Label(frame, text="Subject:").grid(row=3, column=0, pady=10, sticky=W)
subject_entry = ttk.Entry(frame, width=40)
subject_entry.grid(row=3, column=1)

ttk.Label(frame, text="Message:").grid(row=4, column=0, pady=10, sticky=NW)
body_text = Text(frame, width=40, height=10, font=("Segoe UI", 10))
body_text.grid(row=4, column=1)

# ---------- ATTACHMENT SECTION ----------
attachment_var = StringVar() #This creates a new StringVar object called attachment_var. It’s usually defined before you create the GUI widgets 
ttk.Label(frame, text="Attachment:").grid(row=5, column=0, pady=10, sticky=W)
attachment_entry = ttk.Entry(frame, width=30, textvariable=attachment_var)
attachment_entry.grid(row=5, column=1, sticky=W)
browse_button = ttk.Button(frame, text="Browse", command=browse_file)
browse_button.grid(row=5, column=1, sticky=E)

# ---------- SEND BUTTON ----------
send_button = ttk.Button(frame, text="Send Email", command=send_email)
send_button.grid(row=6, column=1, pady=20, sticky=E)

root.mainloop()
