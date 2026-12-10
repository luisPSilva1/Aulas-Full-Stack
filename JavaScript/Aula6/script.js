const titulo = document.querySelector("#titulo");
const mensagem = document.querySelector("#mensagem");

const btnAlterar = document.getElementById("btnAlterar");

btnAlterar.addEventListener("click", function () {
    titulo.textContent = "Texto alterado!";
    mensagem.textContent = "O conteúdo foi alterado pelo DOM."
});