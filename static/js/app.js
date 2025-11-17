const API_BASE = '/api';

let accessToken = null;

function showMessage(elementId, message, type = 'success') {
    const element = document.getElementById(elementId);
    element.innerHTML = `<div class="alert alert-${type === 'success' ? 'success' : 'danger'} alert-dismissible fade show" role="alert">
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    </div>`;
}

function login() {
    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;

    fetch(`${API_BASE}/login/`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ username, password })
    })
    .then(response => response.json())
    .then(data => {
        if (data.access) {
            accessToken = data.access;
            showMessage('auth-status', '¡Inicio de sesión exitoso!', 'success');
            document.getElementById('auth-section').style.display = 'none';
            document.getElementById('protected-section').style.display = 'contents';
        } else {
            showMessage('auth-status', 'Error en las credenciales', 'error');
        }
    })
    .catch(error => {
        console.error('Error:', error);
        showMessage('auth-status', 'Error de conexión', 'error');
    });
}

function apiRequest(endpoint, elementId, requiresAuth = false) {
    const headers = {
        'Content-Type': 'application/json',
    };

    if (requiresAuth && accessToken) {
        headers['Authorization'] = `Bearer ${accessToken}`;
    }

    fetch(`${API_BASE}${endpoint}`, {
        headers: headers
    })
    .then(response => {
        if (response.status === 401) {
            showMessage(elementId, 'No autorizado - Inicie sesión primero', 'error');
            return;
        }
        return response.json();
    })
    .then(data => {
        if (data) {
            displayData(elementId, data);
        }
    })
    .catch(error => {
        console.error('Error:', error);
        showMessage(elementId, 'Error al cargar datos', 'error');
    });
}

function displayData(elementId, data) {
    const container = document.getElementById(elementId);

    if (Array.isArray(data)) {
        if (data.length === 0) {
            container.innerHTML = '<div class="alert alert-info">No hay datos disponibles</div>';
            return;
        }

        let html = '<div class="data-container">';
        data.forEach(item => {
            html += '<div class="data-item">';
            if (item.nombre) html += `<strong class="text-primary">${item.nombre}</strong><br>`;
            if (item.origen && item.destino) html += `<span class="badge bg-secondary">${item.origen} → ${item.destino}</span><br>`;
            if (item.matricula) html += `<small class="text-muted">Matrícula: ${item.matricula}</small><br>`;
            if (item.estado) {
                const estadoClass = item.estado === 'disponible' ? 'success' : item.estado === 'en_mantenimiento' ? 'warning' : 'secondary';
                html += `<span class="badge bg-${estadoClass}">Estado: ${item.estado}</span><br>`;
            }
            if (item.activo) {
                const activoClass = item.activo === 'activo' ? 'success' : 'danger';
                html += `<span class="badge bg-${activoClass}">Activo: ${item.activo}</span><br>`;
            }
            if (item.fecha_despacho) html += `<small class="text-muted">Fecha: ${new Date(item.fecha_despacho).toLocaleDateString()}</small><br>`;
            if (item.descripcion) html += `<em>${item.descripcion}</em><br>`;
            html += '</div>';
        });
        html += '</div>';
        container.innerHTML = html;
    } else {
        container.innerHTML = `<pre class="bg-light p-3 rounded">${JSON.stringify(data, null, 2)}</pre>`;
    }
}

function loadRutas() {
    apiRequest('/rutas/', 'rutas-data');
}

function loadClientes() {
    apiRequest('/clientes/', 'clientes-data');
}

function loadAeronaves() {
    apiRequest('/aeronaves/', 'aeronaves-data', true);
}

function loadPilotos() {
    apiRequest('/pilotos/', 'pilotos-data', true);
}

function loadDespachos() {
    apiRequest('/despachos/', 'despachos-data', true);
}

// Initialize
document.addEventListener('DOMContentLoaded', function() {
    // Add enter key support for login
    document.getElementById('username').addEventListener('keypress', function(e) {
        if (e.key === 'Enter') login();
    });
    document.getElementById('password').addEventListener('keypress', function(e) {
        if (e.key === 'Enter') login();
    });
});