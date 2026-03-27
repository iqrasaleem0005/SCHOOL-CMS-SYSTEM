// Global UI Functions
function openModal(id) {
    const modal = document.getElementById(id);
    if (modal) modal.style.display = 'block';
}

function closeModal(id) {
    const modal = document.getElementById(id);
    if (modal) modal.style.display = 'none';
}

document.addEventListener('DOMContentLoaded', () => {
    // Basic setup if any
    console.log('App Initialized');
});

// Global Toast singleton components
const Toast = {
  show(message, type = 'success', duration = 4000) {
    let container = document.querySelector('.toast-container');
    if (!container) {
      container = document.createElement('div');
      container.className = 'toast-container';
      document.body.appendChild(container);
    }
    
    const toast = document.createElement('div');
    toast.className = `toast toast-${type}`;
    toast.innerHTML = `
      <div class="toast-content">${message}</div>
      <div class="toast-progress"><div class="toast-progress-bar" style="transition-duration: ${duration}ms"></div></div>
    `;
    
    container.appendChild(toast);
    
    // Animate progress
    setTimeout(() => {
      const bar = toast.querySelector('.toast-progress-bar');
      if(bar) bar.style.width = '0%';
    }, 50);

    setTimeout(() => {
      toast.remove();
    }, duration);
  }
};

window.App = new AppRouter();
