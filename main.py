from flask import Flask, render_template, request,session
from flask_mysqldb import MySQL


app = Flask(__name__)

app.secret_key = "pari"
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'AJsuper@2'
app.config['MYSQL_DB'] = 'hr_erp_db'

con = MySQL(app)
@app.route('/')
def index_page():
    return render_template('index.html')
@app.route('/about')
def about_page():
    return render_template('aboutus.html')
@app.route('/admin')
def admin_page():
    return render_template('adminlogin.html')

@app.route('/contact')
def contact_page():
    return render_template('contact.html')
@app.route('/admin_dashboard' , methods = ['Post'])
def admin_dashboard_page():
    u = request.form['txtuser']
    p = request.form['txtpass']
    if(u == "admin" and p == "12345"):
        session["name"] = "PARI"
        return render_template('admin_dashboard.html')
    else:
        msg = "invalid username or password"
        return render_template('adminlogin.html',message = msg)

@app.route('/admin_add')
def admin_add_page():
    return render_template('admin_addemp.html')

@app.route('/admin_show')
def admin_show_page():
    cur = con.connection.cursor()
    cur.execute('select empid,empname,designation from registration')
    emplist =cur.fetchall()

    return render_template('admin_showemp.html', recordlist = emplist)

@app.route('/admin_search')
def admin_searchemp_page():
    return render_template('admin_searchemp.html')
@app.route('/save', methods = ["post"])
def save_page():
    i = request.form['txtId']
    n = request.form['txtName']
    e = request.form['txtEmail']
    m = request.form['txtMobile']
    d = request.form['txtDesignation']
    s = request.form['txtSalary']

    cur = con.connection.cursor()
    cur.execute('insert into registration(empid,empname,mail,mobile,designation,salary) values(%s,%s,%s,%s,%s,%s)' , (i,n,e,m,d,s))
    con.connection.commit()
    cur.close()
    return render_template('admin_reg_success.html')

@app.route('/admin_emp_profile')
def admin_emp_profile_page():
    id = request.args.get('eid')
    cur = con.connection.cursor()
    cur.execute('select empid,empname,mail,mobile,designation,salary from registration where empid= '+id)
    emplist =cur.fetchall()
    return render_template('admin_emp_profile.html',recordlist  = emplist)
    #return render_template('admin_emp_profile.html')
@app.route('/admin_emp_update',methods = ["post"])
def admin_emp_update_page():
    i = request.form['txtId']
    n = request.form['txtName']
    e = request.form['txtEmail']
    m = request.form['txtMobile']
    d = request.form['txtDesignation']
    s = request.form['txtSalary']
    cur = con.connection.cursor()
    cur.execute('update registration set empname=%s,mail=%s,mobile=%s,designation=%s,salary=%s where empid=%s',(n,e,m,d,s,i,))
    con.connection.commit()

    return render_template('admin_update_success.html')
@app.route('/admin_emp_delete')
def admin_emp_delete_page():
    i = request.args.get('id')
    print("email:"+i)
    cur = con.connection.cursor()
    cur.execute('delete from registration where empid=%s',(i,))
    con.connection.commit()
    cur.close()
    return render_template('admin_delete_success.html')

@app.route('/admin_emp_search',methods = ["post"])
def admin_emp_search_page():
    n = request.form['txtName']
    print(n)
    cur = con.connection.cursor()
    cur.execute("select * from registration where empname like '" +n+" %'")

    emplist = cur.fetchall()
    cur.close()
    return render_template('admin_search_resultprocess.html',recordlist = emplist)
@app.route('/logout')
def logout_page():
    session["name"] = None
    return render_template("adminlogin.html")




app.run(debug=True)