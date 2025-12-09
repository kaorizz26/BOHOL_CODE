from flask import Flask, request,  flash, render_template
from flask_mysqldb import MySQL

app=Flask(__name__)
app.secret_key="mike"

app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DB'] = 'invent'
app.config['MYSQL_CURSORCLASS'] = 'DictCursor'	
mysql=MySQL(app)

@app.route("/")
def index():
    cursor=mysql.connection.cursor()
    sql="select * from customer"
    cursor.execute(sql)
    data=cursor.fetchall()
    cursor.close()
    return render_template("template.html", data=data)
     
@app.route("/add", methods=["POST", "GET"])
def insert():
       if request.method=='POST':
        id=request.form['id']
        nym=request.form['nme']
        addr=request.form['addr']
        cur=mysql.connection.cursor()
        sql="insert into customer values(%s, %s, %s)"
        cur.execute(sql, (id, nym, addr))
        mysql.connection.commit()
        cur.close()
        return 'The record has been saved'

@app.route("/edit/<custno>")
def edit(custno):
    cur=mysql.connection.cursor()
    sql="select * from customer where custno=%s"
    cur.execute(sql, (custno,))
    result=cur.fetchone()
    #mysql.connection.commit()
    cur.close()
    return render_template('edit_form.html',  data=result)
 
@app.route("/edit_record", methods=["POST", "GET"])
def edit_record():
    if request.method=="POST":
        no=request.form['id']
        nme=request.form['nme']
        addr=request.form['addr']
        cur=mysql.connection.cursor()
        sql="update customer set custname=%s, custasddr=%s where custno=%s"
        cur.execute(sql, (nme,addr,no))
        mysql.connection.commit()
        cur.close()
        flash("The record has been updated!", "success")
    return render_template("edit_form.html", data=None)
 
@app.route("/delete/<custno>")
def delete(custno):
    cur=mysql.connection.cursor()
    sql="delete from customer where custno=%s"
    cur.execute(sql, (custno,))
    mysql.connection.commit()
    cur.close()
    return "Record deleted"  


@app.route("/index2")
def msg():
    flash("Tiburan", "error")
    flash("NagCR", "success")
    return render_template("template.html")
     

if __name__=='__main__':
    app.run(debug=True)