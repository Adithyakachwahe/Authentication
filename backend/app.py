from flask import Flask , request , jsonify
from flask_cors import CORS
from pymongo import MongoClient
from flask_bcrypt import Bcrypt


app = Flask(__name__)
bcrypt = Bcrypt(app)
CORS(app)

def db_init():
    client = MongoClient('mongodb://localhost:27017/')
    db = client['Flask']
    users = db['users']
    return users

@app.route('/register',methods=['POST'])
def register():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')
    
    if not data or not email or not password:
        return jsonify({'error':'Please provide valid data!'})

    users = db_init()
    user = users.find_one({'email':email})

    if(user):
        return jsonify({'error':'User Already Exists, Please login!'})
    else:
        pw_hash = pw_hash = bcrypt.generate_password_hash(password).decode('utf-8')
        users.insert_one({'email':email , 'password':pw_hash})
        return jsonify({'success':'User Added!'})
    
@app.route('/login',methods=['POST'])
def login():
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')
    
    if not data or not email or not password:
        return jsonify({'error':'Please provide valid data!'})

    users = db_init()
    user = users.find_one({'email':email})
    if(user):
        if(bcrypt.check_password_hash(user['password'].encode('utf-8'), password)):
            return jsonify({'success':'Login successfull!'})
        else:
            return jsonify({'error':'Invalid Password!'})
    else:
        return jsonify({'error':'User not found! Please register!'})



if __name__ == '__main__':
    app.run(debug=True)