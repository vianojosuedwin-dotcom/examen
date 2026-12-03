// Creado por Edwin Josue Sanchez Viano
// sanchez viano edwin josue

document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("formExamen");
  const totalPreguntas = Number(form.dataset.total || 20);
  const contadorRespondidas = document.getElementById("contadorRespondidas");
  const progresoPorcentaje = document.getElementById("progresoPorcentaje");
  const barraRelleno = document.getElementById("barraRelleno");
  const avisoFaltantes = document.getElementById("avisoFaltantes");
  const panelResultado = document.getElementById("panelResultado");
  const textoCalificacion = document.getElementById("textoCalificacion");
  const textoAciertos = document.getElementById("textoAciertos");
  const badgeCalificacion = document.getElementById("badgeCalificacion");
  const btnReiniciar = document.getElementById("btnReiniciar");

  function obtenerRespuestas() {
    const respuestas = {};
    for (let i = 1; i <= totalPreguntas; i++) {
      const marcada = form.querySelector(`input[name="pregunta_${i}"]:checked`);
      if (marcada) {
        respuestas[String(i)] = Number(marcada.value);
      }
    }
    return respuestas;
  }

  function actualizarProgreso() {
    const respondidas = Object.keys(obtenerRespuestas()).length;
    const porcentaje = Math.round((respondidas / totalPreguntas) * 100);
    contadorRespondidas.textContent = `Respondidas: ${respondidas} / ${totalPreguntas}`;
    progresoPorcentaje.textContent = `${porcentaje}%`;
    barraRelleno.style.width = `${porcentaje}%`;
  }

  form.addEventListener("change", () => {
    avisoFaltantes.classList.add("oculto");
    actualizarProgreso();
  });

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    const respuestas = obtenerRespuestas();
    const cantidadRespondidas = Object.keys(respuestas).length;

    if (cantidadRespondidas < totalPreguntas) {
      const faltan = totalPreguntas - cantidadRespondidas;
      avisoFaltantes.textContent = `Te faltan ${faltan} pregunta(s) por responder antes de calificar.`;
      avisoFaltantes.classList.remove("oculto");
      return;
    }

    avisoFaltantes.classList.add("oculto");

    const response = await fetch("/api/calificar", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ respuestas }),
    });

    const data = await response.json();

    textoCalificacion.textContent = `Calificación: ${data.calificacion} / ${data.calificacion_maxima}`;
    textoAciertos.textContent = `${data.aciertos} de ${data.total} aciertos (${data.puntos_por_pregunta} pts cada una)`;
    badgeCalificacion.textContent = `${Number(data.calificacion).toFixed(1)}`;
    panelResultado.classList.remove("oculto");

    data.detalle.forEach((item) => {
      const card = document.getElementById(`card-${item.id}`);
      const feedback = document.getElementById(`feedback-${item.id}`);
      card.classList.remove("correcta", "incorrecta");
      card.classList.add(item.es_correcta ? "correcta" : "incorrecta");

      const labels = card.querySelectorAll(".opcion");
      labels.forEach((label, idx) => {
        label.classList.remove("opcion-correcta", "opcion-incorrecta");
        if (idx === item.correcta) {
          label.classList.add("opcion-correcta");
        } else if (idx === item.seleccion && !item.es_correcta) {
          label.classList.add("opcion-incorrecta");
        }
      });

      const marca = item.es_correcta ? "✓ Correcta (+0.5 pts)" : "✕ Incorrecta (0 pts)";
      feedback.textContent = `${marca} — ${item.explicacion}`;
      feedback.classList.remove("oculto");
    });

    panelResultado.scrollIntoView({ behavior: "smooth", block: "start" });
  });

  btnReiniciar.addEventListener("click", () => {
    form.reset();
    panelResultado.classList.add("oculto");
    avisoFaltantes.classList.add("oculto");

    for (let i = 1; i <= totalPreguntas; i++) {
      const card = document.getElementById(`card-${i}`);
      const feedback = document.getElementById(`feedback-${i}`);
      card.classList.remove("correcta", "incorrecta");
      feedback.classList.add("oculto");
      feedback.textContent = "";
      card.querySelectorAll(".opcion").forEach((op) => {
        op.classList.remove("opcion-correcta", "opcion-incorrecta");
      });
    }

    actualizarProgreso();
    window.scrollTo({ top: 0, behavior: "smooth" });
  });

  const canvas = document.getElementById("fondoCanvas");
  const ctx = canvas.getContext("2d");
  let particulas = [];

  function ajustarCanvas() {
    canvas.width = window.innerWidth;
    canvas.height = window.innerHeight;
  }

  function crearParticulas() {
    const total = Math.min(45, Math.floor((canvas.width * canvas.height) / 32000));
    particulas = Array.from({ length: total }, () => ({
      x: Math.random() * canvas.width,
      y: Math.random() * canvas.height,
      r: Math.random() * 2.2 + 0.8,
      vy: Math.random() * 0.45 + 0.15,
      alpha: Math.random() * 0.45 + 0.15,
    }));
  }

  function animarCanvas() {
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    for (const p of particulas) {
      p.y -= p.vy;
      if (p.y < -10) {
        p.y = canvas.height + 10;
        p.x = Math.random() * canvas.width;
      }
      ctx.beginPath();
      ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
      ctx.fillStyle = `rgba(96, 165, 250, ${p.alpha})`;
      ctx.fill();
    }
    requestAnimationFrame(animarCanvas);
  }

  ajustarCanvas();
  crearParticulas();
  animarCanvas();
  window.addEventListener("resize", () => {
    ajustarCanvas();
    crearParticulas();
  });
});
