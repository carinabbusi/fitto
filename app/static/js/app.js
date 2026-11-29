document.querySelectorAll("[data-copiar]").forEach((botao) => {
  botao.addEventListener("click", async () => {
    const texto = botao.dataset.copiar;
    try {
      await navigator.clipboard.writeText(texto);
    } catch {
      const campo = document.createElement("textarea");
      campo.value = texto;
      document.body.appendChild(campo);
      campo.select();
      document.execCommand("copy");
      campo.remove();
    }
    const aviso = document.querySelector(".copiado");
    if (aviso) {
      aviso.classList.add("visivel");
      setTimeout(() => aviso.classList.remove("visivel"), 1800);
    }
  });
});

document.querySelectorAll("[data-mostrar-senha]").forEach((botao) => {
  botao.addEventListener("click", () => {
    const campo = document.getElementById(botao.dataset.mostrarSenha);
    const visivel = campo.type === "text";
    campo.type = visivel ? "password" : "text";
    botao.textContent = visivel ? "MOSTRAR" : "OCULTAR";
  });
});
