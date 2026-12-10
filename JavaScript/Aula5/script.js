let saldo = 1000;
let opcao;

while (opcao !== "4") {

    opcao = prompt(
        "=== CAIXA ELETRÔNICO ===" +
        "\n1 - Consultar saldo" +
        "\n2 - Depositar" +
        "\n3 - Sacar" +
        "\n4 - Sair"
    );

    if (opcao === "1") {
        if (saldo > 0) {
            alert("Saldo atual: R$ " + saldo);
        }
        else {
            alert("Você não tem saldo disponível!")
        }
    }
    else if(opcao === "2"){
        let saldo = Number(prompt("Digite qual o valor que você deseja adicionar:")) 
    }
}