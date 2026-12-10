// Solicita o nome do usuário
let nome = prompt("Digite seu nome:");

// Solicita a idade
let idade = Number(prompt("Digite sua idade:"));

// Operadores
let anoQueVem = idade + 1; // operador de adição
let maiorDeIdade = idade >= 18; // operador de comparação

// Exibe os resultados
alert(
    "Olá, " + nome +
    "\n Sua idade é: " + idade +
    "\n Ano que vem você terá: " + anoQueVem +
    "\n É maior de idade? " + maiorDeIdade
);