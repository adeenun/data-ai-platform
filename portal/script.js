const services = [
    { id: 'overview', name: 'Overview', icon: 'fas fa-home', url: 'overview' },
    { id: 'jupyter', name: 'Jupyter Notebook', icon: 'fas fa-book-open', url: 'http://localhost:8888' },
    { id: 'sqleditor', name: 'SQL Editor', icon: 'fas fa-database', url: 'http://localhost:8082' },
    { id: 'airflow', name: 'Airflow Orchestration', icon: 'fas fa-wind', url: 'http://localhost:8080' },
    { id: 'spark', name: 'Spark Jobs', icon: 'fas fa-bolt', url: 'http://localhost:8081' },
    { id: 'minio', name: 'MinIO Data Lake', icon: 'fas fa-cube', url: 'http://localhost:9001' },
    { id: 'unitycatalog', name: 'Unity Catalog', icon: 'fas fa-book', url: 'http://localhost:3002' },
    { id: 'mlflow', name: 'MLflow Registry', icon: 'fas fa-brain', url: 'http://localhost:5001' },
    { id: 'grafana', name: 'Grafana Monitoring', icon: 'fas fa-chart-pie', url: 'http://localhost:3000' }
];

document.addEventListener('DOMContentLoaded', () => {
    const navList = document.getElementById('navList');
    const iframe = document.getElementById('contentFrame');
    const pageTitle = document.getElementById('pageTitle');
    const openNewTabBtn = document.getElementById('openNewTabBtn');
    const loadingOverlay = document.getElementById('loadingOverlay');

    let currentUrl = '';

    // Session Check
    if (!localStorage.getItem('sso_logged_in')) {
        window.location.href = 'login.html';
        return;
    }
    
    // Auth Cache for MinIO
    let minioAuthenticated = false;

    // Helper: Auto Login to MinIO via API
    async function autoLoginMinio() {
        if (minioAuthenticated) return;
        try {
            await fetch('http://localhost:9001/api/v1/login', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({
                    accessKey: localStorage.getItem('sso_user'),
                    secretKey: localStorage.getItem('sso_pass')
                })
            });
            minioAuthenticated = true;
        } catch (e) {
            console.error('Auto-login MinIO failed:', e);
        }
    }

    // Handle Iframe Source with Auto-Login capabilities
    async function loadService(service) {
        if (service.id === 'overview') {
            loadingOverlay.style.display = 'flex';
            loadingOverlay.style.opacity = '1';
            iframe.src = 'overview.html';
            openNewTabBtn.style.display = 'none';
        } else {
            loadingOverlay.style.display = 'flex';
            loadingOverlay.style.opacity = '1';
            openNewTabBtn.style.display = 'block';
            currentUrl = service.url;

            // Auto-login handlers
            if (service.id === 'minio') {
                await autoLoginMinio();
                iframe.src = service.url;
            } else if (service.id === 'sqleditor') {
                iframe.src = service.url;
            } else if (service.id === 'jupyter') {
                // Append token to bypass login screen
                iframe.src = `${service.url}?token=${localStorage.getItem('sso_pass')}`;
            } else {
                iframe.src = service.url;
            }
        }
    }

    // Render Navigation
    services.forEach(service => {
        const li = document.createElement('li');
        li.className = 'nav-item';
        
        const a = document.createElement('a');
        a.className = 'nav-link';
        if (service.id === 'overview') a.classList.add('active');
        a.href = '#';
        
        a.innerHTML = `<i class="${service.icon}"></i> <span>${service.name}</span>`;
        
        a.addEventListener('click', async (e) => {
            e.preventDefault();
            
            // Update Active State
            document.querySelectorAll('.nav-link').forEach(link => link.classList.remove('active'));
            a.classList.add('active');
            
            // Update Header
            pageTitle.textContent = service.name;
            
            await loadService(service);
        });
        
        li.appendChild(a);
        navList.appendChild(li);
    });

    // Add Logout Button
    const logoutBtn = document.createElement('li');
    logoutBtn.className = 'nav-item';
    logoutBtn.style.marginTop = 'auto';
    logoutBtn.innerHTML = `<a href="#" class="nav-link text-danger"><i class="fas fa-sign-out-alt"></i> <span>Logout</span></a>`;
    logoutBtn.addEventListener('click', () => {
        localStorage.removeItem('sso_logged_in');
        window.location.href = 'login.html';
    });
    navList.appendChild(logoutBtn);

    // Handle Iframe Load Event
    iframe.addEventListener('load', () => {
        loadingOverlay.style.opacity = '0';
        setTimeout(() => loadingOverlay.style.display = 'none', 300);
    });

    // Open in New Tab Button
    openNewTabBtn.addEventListener('click', () => {
        if (currentUrl) {
            window.open(currentUrl, '_blank');
        }
    });

    // Trigger Overview Load Initially
    document.querySelector('.nav-link').click();
});
