// Dohvati sve elemente s klasom "review-card-rating"
const reviewCards = document.querySelectorAll(".review-card-rating");

// Obiđi ih forEachom
reviewCards.forEach((reviewCard) => {
    // Dohvati dijete s klasom "stars"
    const starsWrap = reviewCard.querySelector(".stars");

    // Dohvati dijete s klasom "rating-value-small"
    const ratingValue = reviewCard.querySelector(".rating-value-small");

    let currentRating = parseFloat(ratingValue.textContent || "3.0") || 3;

    buildStars(starsWrap, currentRating);
});

function buildStars(starsWrap, currentRating) {
    starsWrap.innerHTML = "";
    for (let i = 1; i <= 5; i++) {
        const star = document.createElement("div");
        star.className = "star";
        star.dataset.star = i;

        const fill = document.createElement("div");
        fill.className = "star-fill";
        star.appendChild(fill);

        starsWrap.appendChild(star);
    }
    paintStars(starsWrap, currentRating);
}

function paintStars(starsWrap, value) {
    const stars = starsWrap.querySelectorAll(".star");
    stars.forEach((star, index) => {
        const starIndex = index + 1;
        const fill = star.querySelector(".star-fill");

        if (value >= starIndex) {
            fill.style.width = "100%";
        } else if (value === starIndex - 0.5) {
            fill.style.width = "41%";
        } else {
            fill.style.width = "0%";
        }
    });
}
