// Función para generar estrellas de rating
function generateStarRating(rating) {
  const fullStars = Math.floor(rating);
  const halfStar = rating % 1 >= 0.5;
  const emptyStars = 5 - fullStars - (halfStar ? 1 : 0);
  
  let starsHTML = '';
  
  for (let i = 0; i < fullStars; i++) {
    starsHTML += '<i class="fas fa-star"></i>';
  }
  
  if (halfStar) {
    starsHTML += '<i class="fas fa-star-half-alt"></i>';
  }
  
  for (let i = 0; i < emptyStars; i++) {
    starsHTML += '<i class="far fa-star"></i>';
  }
  
  return starsHTML;
}

// Función para manejar la búsqueda en tiempo real
function setupSearch() {
  const searchInput = document.getElementById('searchInput');
  if (searchInput) {
    searchInput.addEventListener('input', function() {
      const query = this.value.toLowerCase();
      const bookItems = document.querySelectorAll('.book-item');
      
      bookItems.forEach(item => {
        const title = item.querySelector('h3').textContent.toLowerCase();
        const author = item.querySelector('.book-meta').textContent.toLowerCase();
        const category = item.querySelector('.book-category').textContent.toLowerCase();
        
        if (title.includes(query) || author.includes(query) || category.includes(query)) {
          item.style.display = 'block';
        } else {
          item.style.display = 'none';
        }
      });
    });
  }
}

// Función para manejar filtros
function setupFilters() {
  const filterCategory = document.getElementById('filterCategory');
  const filterRating = document.getElementById('filterRating');
  const sortBy = document.getElementById('sortBy');
  
  if (filterCategory) {
    filterCategory.addEventListener('change', applyFilters);
  }
  
  if (filterRating) {
    filterRating.addEventListener('change', applyFilters);
  }
  
  if (sortBy) {
    sortBy.addEventListener('change', applyFilters);
  }
}

function applyFilters() {
  // Esta función se manejará del lado del servidor
  // Los filtros se aplican mediante envío de formulario
  document.querySelector('.filter-form').submit();
}

// Función para inicializar todo
document.addEventListener('DOMContentLoaded', function() {
  setupSearch();
  setupFilters();
  
  // Añadir token CSRF a todos los formularios AJAX
  const csrfToken = document.querySelector('[name=csrfmiddlewaretoken]');
  if (csrfToken) {
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
      if (!form.querySelector('input[name="csrfmiddlewaretoken"]')) {
        const hiddenInput = document.createElement('input');
        hiddenInput.type = 'hidden';
        hiddenInput.name = 'csrfmiddlewaretoken';
        hiddenInput.value = csrfToken.value;
        form.appendChild(hiddenInput);
      }
    });
  }
  
  // Control deslizante de rating en búsqueda avanzada
  const ratingSlider = document.getElementById('minRating');
  const ratingValue = document.getElementById('ratingValue');
  
  if (ratingSlider && ratingValue) {
    ratingSlider.addEventListener('input', function() {
      ratingValue.textContent = this.value;
    });
  }
  
  // Funcionalidad de pestañas en panel de administración
  const tabButtons = document.querySelectorAll('.tab-btn');
  if (tabButtons.length > 0) {
    tabButtons.forEach(button => {
      button.addEventListener('click', function() {
        // Desactivar todas las pestañas
        document.querySelectorAll('.tab-btn').forEach(btn => btn.classList.remove('active'));
        document.querySelectorAll('.tab-content').forEach(content => content.classList.remove('active'));
        
        // Activar la pestaña seleccionada
        this.classList.add('active');
        document.getElementById(`${this.dataset.tab}-tab`).classList.add('active');
      });
    });
  }
});