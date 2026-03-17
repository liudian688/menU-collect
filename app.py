from flask import Flask, request, render_template, redirect, url_for, jsonify
from models import CollectUser, db
from flask_migrate import Migrate
from werkzeug.security import generate_password_hash, check_password_hash
import jwt

from config import BaseConfig

app = Flask(__name__)
app.config.from_object(BaseConfig)

db.init_app(app)
migrate = Migrate(app, db)

# ======================================
@app.before_request
def before_request():
    if request.endpoint == 'static':
        return None
    token = request.headers.get('Authorization')
    if not token:
        return jsonify({'msg': '未授权'}), 401
    try:
        token = token.split(' ')[1]
        data = jwt.decode(token, app.config['JWT_SECRET_KEY'], algorithms=['HS256'])
        current_user = CollectUser.query.filter_by(id=data['id']).first()
        if not current_user:
            return jsonify({'msg': '未授权'}), 401
    except:
        return jsonify({'msg': '未授权'}), 401

# ======================================
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'GET':
        return render_template('register.html')
    else:
        json_data = request.get_json()

        username = json_data.get('username')

        if not all([username, json_data.get('password'), json_data.get('confirm')]):
            return jsonify({'msg': '请填写完整信息'}), 400
        if json_data.get('password') != json_data.get('confirm'):
            return jsonify({'msg': '两次密码不一致'}), 400
        # 检查用户名是否已存在
        existing_user = CollectUser.query.filter_by(username=username).first()
        if existing_user:
            return jsonify({'msg': '用户名已存在'}), 400
        
        # 创建新用户
        new_user = CollectUser(username=username, password=generate_password_hash(json_data.get('password')))
        db.session.add(new_user)
        db.session.commit()

        return jsonify({'msg': '注册成功'}), 201
    
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'GET':
        return render_template('login.html')
    else:
        json_data = request.get_json()

        username = json_data.get('username')
        password = json_data.get('password')

        if not all([username, password]):
            return jsonify({'msg': '请填写完整信息'}), 400
        
        # 检查用户名是否存在
        user = CollectUser.query.filter_by(username=username).first()
        if not user:
            return jsonify({'msg': '用户名不存在'}), 404
        
        # 检查密码是否正确
        if not check_password_hash(user.password, password):
            return jsonify({'msg': '密码错误'}), 401
        
        # 生成 JWT 令牌
        token = jwt.encode({'id': user.id, 'username': username}, app.config['JWT_SECRET_KEY'], algorithm='HS256')
        
        return jsonify({'msg': '登录成功', 'token': token}), 200
    
@app.route('/profile', methods=['GET', 'POST'])
def profile():
    if request.method == 'GET':
        return render_template('profile.html')
    else:
        json_data = request.get_json()
        username = json_data.get('username')

        password = json_data.get('password')
        confirm = json_data.get('confirm')

        if not all([password, confirm]):
            return jsonify({'msg': '请填写完整信息'}), 400
        if password != confirm:
            return jsonify({'msg': '两次密码不一致'}), 400
        
        # 检查用户名是否存在
        user = CollectUser.query.filter_by(username=username).first()
        if not user:
            return jsonify({'msg': '用户名不存在'}), 404
        
        # 检查密码是否正确
        if not check_password_hash(user.password, password):
            return jsonify({'msg': '密码错误'}), 401
        
        return jsonify({'msg': '登录成功'}), 200
    

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5500)
