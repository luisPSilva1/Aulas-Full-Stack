function calcularPedido() {

    const preco = 25;

    let quantidade = Number(prompt("Quantos hambúrgueres deseja?"));

    let total = preco * quantidade;

    document.getElementById("resultado").textContent =
        `Total do pedido: R$ ${total.toFixed(2)}`;
}