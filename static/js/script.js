
function toggleMobileMenu() {
    const navLinks = document.getElementById("nav-links");

    if (navLinks) {
        navLinks.classList.toggle("open");
    }
}

function showToast(message) {
    const toast = document.getElementById("toast-msg");

    if (!toast) return;

    toast.textContent = message;
    toast.classList.add("show");

    setTimeout(() => {
        toast.classList.remove("show");
    }, 2200);
}

// Make addToCart globally accessible
window.addToCart = async function (productId) {
    console.log("Add to Cart clicked. Product ID:", productId);

    try {
        const response = await fetch("/cart/add", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                product_id: productId
            })
        });

        console.log("Server response status:", response.status);

        const data = await response.json();

        console.log("Server response data:", data);

        if (!response.ok || data.status !== "ok") {
            console.error("Add to cart failed:", data);
            showToast("Could not add product");
            return;
        }

        const badge = document.getElementById("cart-count");

        if (badge) {
            badge.textContent = data.cart_count;
        }

        showToast("Added to cart");

    } catch (error) {
        console.error("Add to cart error:", error);
        showToast("Something went wrong");
    }
};
