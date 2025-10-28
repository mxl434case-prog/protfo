from flask import Flask, render_template, url_for, request, redirect
import csv
import os
app = Flask(__name__)

# print(__name__)#equal to __main__


#**Flask setup and virtual environment leanring
# @app.route("/")
# def hello_world():
#     # print(url_for('static', filename='favicon.ico'))#Grab favicon from static folder
#     return render_template('index.html')#need to create a fold called templates and move the html file to it


# @app.route("/<username>/<int:post_id>")
# def hello_world(username=None, post_id=None):
#     # print(url_for('static', filename='favicon.ico'))#Grab favicon from static folder
#     return render_template('index1.html', name=username, post_id=post_id)
#***

#Build a portfolio

@app.route("/")
def my_home():
    return render_template('index.html')



# @app.route("/index.html")
# def my_home2():
#     return render_template('index.html')


# @app.route("/about.html")
# def about_me():
#     return render_template('about.html')


# @app.route("/works.html")
# def my_work():
#     return render_template('works.html')



# @app.route("/contact.html")
# def my_contact():
#     return render_template('contact.html')


#Using the following code to make it dynamic    
@app.route("/<string:page_name>")
def html_page(page_name):
    return render_template(page_name)


def write_to_file(data):
    with open('database.txt', mode='a') as database:#a:append, but it creates new database text file
        email=data["email"]
        subject=data["subject"]
        message=data["message"]
        file=database.write(f'\n{email},{subject},{message}')



# def write_to_csv(data):#demo from the instructure
#     with open('database.csv', mode='a', newline='') as database2:
#         email=data["email"]
#         subject=data["subject"]
#         message=data["message"]
#         header=[email, subject,message]#this is not a header. It is data row
#         csv_writer=csv.writer(database2, delimiter=',', quotechar='|', quoting=csv.QUOTE_MINIMAL)
#         csv_writer.writerow(header)#Headers are missing     
 
def write_to_csv(data, filename='database.csv'):
    file_exists = os.path.isfile(filename)
    
    with open(filename, mode='a', newline='', encoding='utf-8') as database2:
        fieldnames = ['email', 'subject', 'message']
        writer = csv.DictWriter(database2, fieldnames=fieldnames, delimiter=',', quotechar='"', quoting=csv.QUOTE_MINIMAL)
        
        # Write header only if file is new or empty
        if not file_exists or os.path.getsize(filename) == 0:
            writer.writeheader()
        
        # Write the actual data row
        writer.writerow({
            'email': data['email'],
            'subject': data['subject'],
            'message': data['message']
        })



@app.route('/submit_form', methods=['POST', 'GET'])
def submit_form():
    if request.method =='POST':
        data = request.form.to_dict()
        write_to_csv(data)
        # print(data)      
        return redirect('/thankyou.html')   
    else:
        return "Something went wrong. Please try again!"    