document.querySelectorAll(".editar").forEach(btn => {
    btn.addEventListener("click", async function() {
        const row = btn.closest("tr");
        const id = row.getAttribute("data-id");
        const nome = row.cells[0].innerText.trim();
        const preco = parseFloat(row.cells[1].innerText.replace("R$", "").trim());

        if (!nome || isNaN(preco)) {
            alert("Preencha corretamente os campos!");
            return;
        }

        await fetch(`/update/${id}`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ nome, preco })
        });
        alert("Produto atualizado!");
        location.reload();
    });
});

document.querySelectorAll(".deletar").forEach(btn => {
    btn.addEventListener("click", async function() {
        const row = btn.closest("tr");
        const id = row.getAttribute("data-id");

        await fetch(`/delete/${id}`, { method: "POST" });
        location.reload();
    });
});
