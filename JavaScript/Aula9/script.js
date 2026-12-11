// Selecionando os elementos HTML

const formulario = document.getElementById("formCadastro");
const mensagem = document.getElementById("mensagem");

// Evento de envio do formulário

formulario.addEventListener("submit", function (evento) {

    // impede o envio padrão do formulário

    evento.preventDefault();

    // capturando os dados dos campos

    const nome = document.getElementById("nome").value.trim();
    const email = document.getElementById("email").value.trim();
    const idade = Number(document.getElementById("idade").value);
    const senha = document.getElementById("senha").value;

    // Removendo as classes anteriores

    mensagem.classList.remove("erro", "sucesso");

    // validando os campos

    if (nome === ""){

        mensagem.textContent = "O nome é obrigatório!";
        mensagem.classList.add("erro");

    }
    else if (!email.includes("@") || !email.includes(".")){

        mensagem.textContent = "Informe um e-mail válido!"
        mensagem.classList.add("erro");

    }
    else if (!Number.isInteger(idade) || idade < 18){

        mensagem.textContent = "Você precisa ter pelo menos 18 anos!"
        mensagem.classList.add("erro");

    }
    else if (senha.length < 6) {

        mensagem.textContent = "A senha deve possuir pelo menos 6 caracteres!";
        mensagem.classList.add("erro");

    } else {

        formulario.reset();
        mensagem.textContent = "Cadastro realizado com sucesso!";
        mensagem.classList.add("sucesso");

    }

});

// Evento para limpar o formulário

formulario.addEventListener("reset", function() {
    mensagem.textContent = "";
    mensagem.classList.remove("erro", "sucesso");

});
