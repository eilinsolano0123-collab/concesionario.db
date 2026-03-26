// ─── MODAL ELIMINACIÓN ───
function cerrarModal() {
  document.getElementById('modal-eliminar').classList.remove('open');
}

document.addEventListener('DOMContentLoaded', function () {

  // Auto-cerrar alertas
  document.querySelectorAll('.alert').forEach(a => {
    setTimeout(() => {
      a.style.transition = 'opacity 0.5s';
      a.style.opacity = '0';
      setTimeout(() => a.remove(), 500);
    }, 4000);
  });

  // Nav activa
  const path = window.location.pathname;
  document.querySelectorAll('.nav-link').forEach(link => {
    const href = link.getAttribute('href');
    if (href && path.startsWith(href) && href !== '/') link.classList.add('active');
    else if (href === '/' && path === '/') link.classList.add('active');
  });

  // Formato moneda
  document.querySelectorAll('.format-currency').forEach(el => {
    const val = parseFloat(el.textContent.replace(/[^0-9.]/g, ''));
    if (!isNaN(val)) el.textContent = '$ ' + val.toLocaleString('es-CO');
  });

});

// Toggle sidebar móvil
function toggleSidebar() {
  document.querySelector('.sidebar').classList.toggle('open');
}

// ─── DATOS ALEATORIOS ───
const MARCAS_MOTOS = ['Ducati','BMW','Honda','Kawasaki','Yamaha','Aprilia','Triumph','Suzuki','KTM','Harley-Davidson'];
const MODELOS = {
  'Ducati':['Panigale V4','Monster 937','Multistrada V4','DesertX'],
  'BMW':['S1000RR','R1250GS','F900R','M1000R'],
  'Honda':['CBR1000RR-R','CB1000R','Africa Twin','CB650R'],
  'Kawasaki':['Ninja ZX-10R','Z900','Versys 1000','Ninja 650'],
  'Yamaha':['YZF-R1','MT-09','Tracer 9 GT','XSR900'],
  'Aprilia':['RSV4','Tuono V4','RS 660','Tuareg 660'],
  'Triumph':['Street Triple RS','Speed Triple 1200','Tiger 900','Bonneville T120'],
  'Suzuki':['GSX-R1000','SV650','V-Strom 1050','Hayabusa'],
  'KTM':['1290 Super Duke R','890 Adventure','RC 390','Duke 890'],
  'Harley-Davidson':['Fat Boy','Street Glide','Sportster S','Pan America']
};
const COLORES = ['Negro Mate','Rojo','Azul Racing','Blanco Perla','Verde','Naranja','Plata','Gris Titanio'];
const NOMBRES = ['Santiago Reyes','Valentina López','Andrés García','Camila Torres','Sebastián Rojas',
  'Daniela Muñoz','Felipe Castro','Laura Herrera','Juan Medina','María Vargas',
  'Diego Suárez','Isabella Moreno','Carlos Jiménez','Sofía Pérez','Mateo Ruiz'];
const DOMINIOS = ['gmail.com','hotmail.com','yahoo.com','outlook.com'];
const CIUDADES = ['Bogotá','Medellín','Cali','Barranquilla','Bucaramanga','Cartagena','Pereira','Manizales'];
const CALLES = ['Calle','Carrera','Avenida','Diagonal','Transversal'];

function rnd(min, max) { return Math.floor(Math.random() * (max - min + 1)) + min; }
function pick(arr) { return arr[Math.floor(Math.random() * arr.length)]; }

function generarMoto() {
  const marca = pick(MARCAS_MOTOS);
  const modelos = MODELOS[marca] || ['Modelo X'];
  const modelo = pick(modelos);
  const precio = rnd(15, 80) * 1000000;
  const cilindraje = pick([300,390,650,750,765,850,890,998,999,1000,1099,1103,1250,1300]);
  const color = pick(COLORES);
  const año = rnd(2020, 2026);
  return { marca, modelo, precio, cilindraje, color, año };
}

function generarCliente() {
  const nombre = pick(NOMBRES);
  const doc = String(rnd(1000000000, 1099999999));
  const tel = '3' + String(rnd(100000000, 299999999));
  const slug = nombre.toLowerCase().replace(/\s/g, '.').replace(/[áéíóú]/g, c =>
    ({á:'a',é:'e',í:'i',ó:'o',ú:'u'}[c] || c));
  const email = slug + rnd(1,99) + '@' + pick(DOMINIOS);
  const ciudad = pick(CIUDADES);
  const calle = pick(CALLES);
  const direccion = `${calle} ${rnd(1,200)} #${rnd(1,99)}-${rnd(1,99)}, ${ciudad}`;
  return { nombre, documento: doc, telefono: tel, email, direccion };
}

// Llenar formulario moto con datos aleatorios
function fillRandomMoto() {
  const d = generarMoto();
  _setField('marca',      d.marca);
  _setField('modelo',     d.modelo);
  _setField('precio',     d.precio);
  _setField('cilindraje', d.cilindraje);
  _setField('color',      d.color);
  _setField('año',        d.año);
  _showRandomBadge();
}

// Llenar formulario cliente con datos aleatorios
function fillRandomCliente() {
  const d = generarCliente();
  _setField('nombre',    d.nombre);
  _setField('documento', d.documento);
  _setField('telefono',  d.telefono);
  _setField('email',     d.email);
  _setField('direccion', d.direccion);
  _showRandomBadge();
}

function _setField(name, value) {
  const el = document.querySelector(`[name="${name}"]`);
  if (el) {
    el.value = value;
    el.style.transition = 'border-color 0.3s';
    el.style.borderColor = '#ff00c8';
    setTimeout(() => { el.style.borderColor = ''; }, 1200);
  }
}

function _showRandomBadge() {
  let badge = document.getElementById('random-badge');
  if (!badge) {
    badge = document.createElement('span');
    badge.id = 'random-badge';
    badge.className = 'random-badge';
    badge.innerHTML = '⚡ Datos generados';
    const actions = document.querySelector('.topbar-actions');
    if (actions) actions.prepend(badge);
  }
  badge.style.display = 'inline-flex';
  setTimeout(() => { badge.style.display = 'none'; }, 3000);
}
