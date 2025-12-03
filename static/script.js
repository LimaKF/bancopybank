let saldoVisivel = true;
const saldoElement = document.getElementById("valor-saldo");
// Guarda o valor original que veio do Python/HTML
const valorOriginal = saldoElement.innerText; 

function toggleSaldo() {
    const btnIcon = document.querySelector("#btn-eye i");
    
    if (saldoVisivel) {
        // Esconde o saldo
        saldoElement.innerText = "R$ ••••••";
        btnIcon.classList.remove("fa-eye");
        btnIcon.classList.add("fa-eye-slash");
        saldoVisivel = false;
    } else {
        // Mostra o saldo original
        saldoElement.innerText = valorOriginal;
        btnIcon.classList.remove("fa-eye-slash");
        btnIcon.classList.add("fa-eye");
        saldoVisivel = true;
    }
}