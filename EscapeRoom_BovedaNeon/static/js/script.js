document.addEventListener("DOMContentLoaded", function () {
    const btnToggle = document.getElementById("btnToggleReglas");
    const panelReglas = document.getElementById("panelReglas");

    if (btnToggle && panelReglas) {
        btnToggle.addEventListener("click", function () {
            panelReglas.classList.toggle("oculto");
            if (panelReglas.classList.contains("oculto")) {
                btnToggle.textContent = "Ver reglas recursivas";
            } else {
                btnToggle.textContent = "Ocultar reglas recursivas";
            }
        });
    }
});