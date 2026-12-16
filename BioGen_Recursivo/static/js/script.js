document.addEventListener("DOMContentLoaded", function () {
    const btnToggle = document.getElementById("btnToggleReglas");
    const panelReglas = document.getElementById("panelReglas");

    if (btnToggle && panelReglas) {
        btnToggle.addEventListener("click", function () {
            panelReglas.classList.toggle("oculto");
            if (panelReglas.classList.contains("oculto")) {
                btnToggle.textContent = "Ver funciones recursivas";
            } else {
                btnToggle.textContent = "Ocultar funciones recursivas";
            }
        });
    }

    const inputSecuencia = document.getElementById("secuencia");
    const botonesMuestra = document.querySelectorAll(".btn-muestra");

    botonesMuestra.forEach(function (boton) {
        boton.addEventListener("click", function () {
            if (inputSecuencia) {
                inputSecuencia.value = boton.dataset.secuencia;
                inputSecuencia.focus();
            }
        });
    });
});