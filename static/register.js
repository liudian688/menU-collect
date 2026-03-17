document.addEventListener('DOMContentLoaded', function() {
    const registerForm = document.getElementById('registerForm');

    registerForm.addEventListener('submit', function(e) {
        e.preventDefault();

        const username = document.getElementById('username').value;
        const password = document.getElementById('password').value;
        const confirm = document.getElementById('confirm').value;

        // 简单的前端验证
        if (!username || !password || !confirm) {
            alert('请填写完整信息');
            return;
        }

        if (password !== confirm) {
             alert('两次密码不一致');
            return;
        }

        // 发送 POST 请求到注册接口
        fetch('/register', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                username: username,
                password: password,
                confirm: confirm
            })
        })
        .then(response => response.json())
        .then(data => {
            if (data.msg === '注册成功') {
                alert('注册成功');
                // 注册成功，重定向到登录页面
                window.location.href = '/login';
            } else {
                // 显示错误信息
                alert(data.msg || '注册失败');
            }
        })
        .catch(error => {
            console.error('注册请求失败:', error);
            alert('网络错误，请稍后重试');
        });
    });
});