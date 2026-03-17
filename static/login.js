document.addEventListener('DOMContentLoaded', function() {
    const loginForm = document.getElementById('loginForm');

    loginForm.addEventListener('submit', function(e) {
        e.preventDefault();

        const username = document.getElementById('username').value;
        const password = document.getElementById('password').value;

        // 简单的前端验证
        if (!username || !password) {
            alert('请填写完整信息');
            return;
        }

        // 发送 POST 请求到登录接口
        fetch('/login', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                username: username,
                password: password
            })
        })
        .then(response => response.json())
        .then(data => {
            if (data.msg === '登录成功') {
                // 存储JWT令牌到localStorage
                localStorage.setItem('token', data.token);
                // 登录成功，可以重定向到主页或其他页面
                alert('登录成功');
            } else {
                // 显示错误信息
                alert(data.msg || '登录失败');
            }
        })
        .catch(error => {
            console.error('登录请求失败:', error);
            alert('网络错误，请稍后重试');
        });
    });
});