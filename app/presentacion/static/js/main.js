document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll('input[type="file"]').forEach((input) => {
    input.addEventListener("change", () => {
      const file = input.files && input.files[0];
      if (!file) return;
      const max = 10 * 1024 * 1024;
      if (file.size > max) {
        alert("El archivo supera el límite máximo de 10 MB.");
        input.value = "";
      }
    });
  });
});
