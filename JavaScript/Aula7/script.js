// Selecionando elementos HTML

const titulo = document.getElementById("titulo");
const mensagem = document.querySelector("#mensagem");

const btnTexto = document.getElementById("btnTexto");
const btnTema = document.getElementById("btnTema");
const btnDestaque = document.getElementById("btnDestaque");
const btnRestaurar = document.getElementById("btnRestaurar");

// Função para alterar o  conteúdo

function alterarTexto() {
    titulo.textContent = "JavaScript em ação";
    mensagem.textContent = "O conteúdo foi alterado pelo DOM.";
}

// Funçao para alterar o tema

function alterarTema() {
    document.body.classList.toggle("tema-escuro");
}

// Função para destacar a mensagem

function destacarTexto() {
    mensagem.classList.toggle("destaque");
}

// função para restaurar a página

function restaurar() {
    titulo.textContent = "Bem vindo ao sistema!";
    mensagem.textContent = "Aprendendo JavaScript e DOM";
    document.body.classList.remove("tema-escuro");
    mensagem.classList.remove("destaque");
}

// Eventos dos botões

btnTexto.addEventListener("click", alterarTexto);
btnTema.addEventListener("click", alterarTema);
btnDestaque.addEventListener("click", destacarTexto);
btnRestaurar.addEventListener("click", restaurar);