document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("balanceForm");
  form.addEventListener("submit", async function (e) {
    e.preventDefault();

    const formData = new FormData(form);

    try {
      const response = await fetch("/balance", {
        method: "POST",
        body: formData,
      });

      if (!response.ok) {
        throw new Error("Request failed");
      }

      const data = await response.json();

      const totalElem = document.getElementById("finalbalance");

   
      if (data.balance === null) {
        totalElem.textContent = "WALLET NOT FOUND";
        totalElem.style.color = "red";
        totalElem.style.fontSize = "1.2rem";
      } else {
        totalElem.textContent = typeof data.balance === "number"
          ? data.balance.toFixed(2)
          : data.balance;
        totalElem.style.color = ""; // Reset in case of previous red style
        totalElem.style.fontSize = "2.5rem"; // Or your desired default
      }

      document.getElementById("result").style.display = "flex";
    } catch (error) {
      alert("Error fetching balance.");
      console.error(error);
    }
  });
});
