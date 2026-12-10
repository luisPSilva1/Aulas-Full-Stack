let nome = prompt("Digite o nome do aluno:")

let nota1 = Number(prompt("Digite a primeira nota:"))
let nota2 = Number(prompt("Digite a segunda nota:"))

let media = (nota1 + nota2) / 2;

if (media >= 7) {
    alert(
        "Aluno: " + nome +
        "\nMédia: " + media.toFixed(1) +
        "\nSituação: APROVADO"
    );
}

else if (media >= 5 && media < 7) {
    alert(
        "Aluno: " + nome +
        "\nMédia: " + media.toFixed(1) +
        "\nSituação: RECUPERAÇÃO"
    );
}

else {
    alert(
        "Aluno: " + nome +
        "\nMédia: " + media.toFixed(1) +
        "\nSituação: REPROVADO"
    );
}