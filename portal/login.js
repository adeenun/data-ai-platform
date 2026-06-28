document.getElementById('loginForm').addEventListener('submit', function(e) {
    e.preventDefault();
    const user = document.getElementById('username').value;
    const pass = document.getElementById('password').value;
    
    if (user === 'admin' && pass === 'password') {
        localStorage.setItem('sso_logged_in', 'true');
        localStorage.setItem('sso_user', user);
        localStorage.setItem('sso_pass', pass);
        window.location.href = 'index.html';
    } else {
        document.getElementById('error-msg').style.display = 'block';
    }
});
