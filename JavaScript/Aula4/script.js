let nome = prompt("Qual o seu nome?")
let idade = Number(prompt("Qual a sua idade?"))
let possuiCarteira = prompt("Possui CNH? (sim/não)");

if (idade < 18) {
    alert(nome + ", você não tem idade para dirigir ou tirar carteira de habilitação!")
}

else if (idade >= 18 && possuiCarteira.toLowerCase() === "não") {
    alert(nome + ", você tem maioridade mas não tem carteira de habilitação, é necessário tirar uma para dirigir!")
}

else {
    alert(nome + ", você pode dirigir.")
}