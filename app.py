from flask import Flask, render_template, request

# Point template_folder to current directory ('.')
app = Flask(__name__, template_folder='.')

@app.route('/')
def home():
    return render_template('LIS-index.html')

@app.route('/admission')
def admission():
    return render_template('LIS-admission.html')

@app.route('/register')
def register():
    return render_template('LIS-register.html')

@app.route('/submit', methods=['POST'])
def submit_registration():
    student_name = request.form.get('username')
    dob = request.form.get('dob')
    standard = request.form.get('standard')
    gender = request.form.get('gender')
    blood_group = request.form.get('blood_group')
    father_name = request.form.get('father_name')
    mother_name = request.form.get('mother_name')
    parent_email = request.form.get('parent_email')
    parent_mobile = request.form.get('parent_mobile')
    address = request.form.get('address')

    print(f"\n--- NEW REGISTRATION RECEIVED ---")
    print(f"Student Name: {student_name}")
    print(f"DOB: {dob} | Standard: {standard} | Gender: {gender} | Blood Group: {blood_group}")
    print(f"Father: {father_name} | Mother: {mother_name}")
    print(f"Email: {parent_email} | Mobile: {parent_mobile}")
    print(f"Address: {address}\n----------------------------------")

    return render_template('LIS-success.html', student_name=student_name)

@app.route('/submit-inquiry', methods=['GET', 'POST'])
def submit_inquiry():
    if request.method == 'POST':
        name = request.form.get('name')
        mobile = request.form.get('mobile')
        email = request.form.get('email')
        message = request.form.get('message')

        print(f"\n--- NEW CONTACT INQUIRY ---")
        print(f"Name: {name} | Mobile: {mobile}")
        print(f"Email: {email}")
        print(f"Message: {message}")
        print(f"---------------------------")

        return render_template('LIS-contact.html', success=True, name=name)
        
    return render_template('LIS-contact.html')

@app.route('/events')
def events():
    return render_template('LIS-events.html')

@app.route('/sports')
def sports():
    return render_template('LIS-sports.html')

@app.route('/activities')
def activities():
    return render_template('LIS-activities.html')

@app.route('/about')
def about():
    return render_template('LIS-about.html')

@app.route('/contact')
def contact():
    return render_template('LIS-contact.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)