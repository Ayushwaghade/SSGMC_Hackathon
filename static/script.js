document.addEventListener("DOMContentLoaded", function () {
  document
    .querySelector('a[href="#predictions"]')
    .addEventListener("click", function (e) {
      e.preventDefault();
      document
        .getElementById("predictions")
        .scrollIntoView({ behavior: "smooth" });
    });
});

const collegesData = [
  {
    name: "Indian Institute of Technology",
    location: "Mumbai",
    rating: 4.8,
    courses: ["Computer Science", "Electronics", "Mechanical"],
    ranking: "#1 in Engineering",
    fees: "₹2.5L per year",
    image: "/api/placeholder/400/300",
  },
  {
    name: "National Institute of Technology",
    location: "Delhi",
    rating: 4.6,
    courses: ["Civil", "Electrical", "Chemical"],
    ranking: "#3 in Engineering",
    fees: "₹1.8L per year",
    image: "/api/placeholder/400/300",
  },
  {
    name: "Birla Institute of Technology",
    location: "Pilani",
    rating: 4.7,
    courses: ["Software Engineering", "Data Science", "AI/ML"],
    ranking: "#2 in Engineering",
    fees: "₹2.2L per year",
    image: "/api/placeholder/400/300",
  },
];

const jobsData = [
  {
    title: "Senior Software Engineer",
    company: "TechCorp India",
    location: "Bangalore",
    salary: "₹18-25 LPA",
    experience: "5-8 years",
    skills: ["Java", "Spring Boot", "Microservices"],
    posted: "2 days ago",
    type: "Full-time",
  },
  {
    title: "Data Scientist",
    company: "Analytics Hub",
    location: "Hyderabad",
    salary: "₹15-20 LPA",
    experience: "3-5 years",
    skills: ["Python", "Machine Learning", "SQL"],
    posted: "1 day ago",
    type: "Full-time",
  },
  {
    title: "DevOps Engineer",
    company: "Cloud Solutions",
    location: "Pune",
    salary: "₹12-18 LPA",
    experience: "2-4 years",
    skills: ["AWS", "Docker", "Kubernetes"],
    posted: "3 days ago",
    type: "Full-time",
  },
];

function createCollegeCards() {
  const container = document.getElementById("collegeContainer");
  if (!container) return;

  collegesData.forEach((college) => {
    const card = document.createElement("div");
    card.className = "college-card";
    card.innerHTML = `
            <div class="card-image" style="background-image: url('${college.image}')"></div>
            <div class="card-content">
                <h3>${college.name}</h3>
                <p class="location"><i class="fas fa-map-marker-alt"></i> ${college.location}</p>
                <div class="rating">
                    <span>⭐ ${college.rating}</span>
                </div>
                <p class="ranking"><i class="fas fa-trophy"></i> ${college.ranking}</p>
                <p class="fees"><i class="fas fa-money-bill-wave"></i> ${college.fees}</p>
                <button class="view-details-btn">View Details</button>
            </div>
        `;
    container.appendChild(card);
  });
}

function createJobCards() {
  const container = document.getElementById("jobContainer");
  if (!container) return;

  jobsData.forEach((job) => {
    const card = document.createElement("div");
    card.className = "job-card";
    card.innerHTML = `
            <div class="card-content">
                <h3>${job.title}</h3>
                <p class="company"><i class="fas fa-building"></i> ${
                  job.company
                }</p>
                <p class="location"><i class="fas fa-map-marker-alt"></i> ${
                  job.location
                }</p>
                <p class="salary"><i class="fas fa-money-bill-wave"></i> ${
                  job.salary
                }</p>
                <p class="experience"><i class="fas fa-briefcase"></i> ${
                  job.experience
                }</p>
                <div class="skills">
                    <p><i class="fas fa-tools"></i> Required Skills:</p>
                    <div class="skill-tags">
                        ${job.skills
                          .map(
                            (skill) => `<span class="skill-tag">${skill}</span>`
                          )
                          .join("")}
                    </div>
                </div>
                <button class="apply-btn">Apply Now</button>
            </div>
        `;
    container.appendChild(card);
  });
}

function handleSearch() {
  const searchInput = document
    .querySelector(".search-box input")
    .value.toLowerCase();
  const searchCategory = document.querySelector(".search-box select").value;

  if (searchInput.trim() === "") {
    showNotification("Please enter a search term");
    return;
  }

  let results = [];
  switch (searchCategory) {
    case "Colleges":
      results = collegesData.filter(
        (college) =>
          college.name.toLowerCase().includes(searchInput) ||
          college.location.toLowerCase().includes(searchInput) ||
          college.courses.some((course) =>
            course.toLowerCase().includes(searchInput)
          )
      );
      break;
    case "Jobs":
      results = jobsData.filter(
        (job) =>
          job.title.toLowerCase().includes(searchInput) ||
          job.company.toLowerCase().includes(searchInput) ||
          job.skills.some((skill) => skill.toLowerCase().includes(searchInput))
      );
      break;
    default:
      results = [
        ...collegesData.filter(
          (college) =>
            college.name.toLowerCase().includes(searchInput) ||
            college.location.toLowerCase().includes(searchInput)
        ),
        ...jobsData.filter(
          (job) =>
            job.title.toLowerCase().includes(searchInput) ||
            job.company.toLowerCase().includes(searchInput)
        ),
      ];
  }

  showSearchResults(results, searchCategory);
}

function showSearchResults(results, category) {
  console.log(`Found ${results.length} results in ${category}`);
}

function showNotification(message) {
  const notification = document.createElement("div");
  notification.className = `notification info`;
  notification.innerHTML = `
        <i class="fas fa-info-circle"></i>
        <span>${message}</span>
    `;
  document.body.appendChild(notification);

  setTimeout(() => {
    notification.remove();
  }, 3000);
}

function initSmoothScroll() {
  document.querySelectorAll('a[href^="#"]').forEach((anchor) => {
    anchor.addEventListener("click", function (e) {
      e.preventDefault();
      const target = document.querySelector(this.getAttribute("href"));
      if (target) {
        target.scrollIntoView({
          behavior: "smooth",
        });
      }
    });
  });
}

document.addEventListener("DOMContentLoaded", () => {
  createCollegeCards();
  createJobCards();
  initSmoothScroll();

  //   const searchBtn = document.querySelector(".search-btn");
  //   if (searchBtn) {
  //     searchBtn.addEventListener("click", handleSearch);
  //   }
});
document.querySelector(".search-btn").addEventListener("click", function () {
  const query = document.querySelector("input[name='search']").value.trim();
  const category = document.querySelector("select[name='category']").value;

  if (!query) {
    alert("Please enter a search term!");
    return;
  }

  fetch(
    `/search?query=${encodeURIComponent(query)}&category=${encodeURIComponent(
      category
    )}`
  )
    .then((response) => response.json())
    .then((data) => {
      updateResults(data, category);
    })
    .catch((error) => console.error("Error fetching search results:", error));
});

function updateResults(data, category) {
  let container;

  if (category === "colleges") {
    container = document.getElementById("collegeContainer");
  } else if (category === "jobs") {
    container = document.getElementById("jobContainer");
  }

  if (!container) return;

  container.innerHTML = ""; // Clear previous results

  if (data.length === 0) {
    container.innerHTML = `<p>No results found.</p>`;
    return;
  }

  data.forEach((item) => {
    let card = document.createElement("div");
    card.classList.add("college-card");

    // Create a clickable link for the college name
    card.innerHTML = `<h3>
        <a href="/college/${encodeURIComponent(
          item["College Name"]
        )}" class="college-link">
          ${item["College Name"]}
        </a>
      </h3>
      <p>${item["City"] || "Details unavailable"}</p>`;

    container.appendChild(card);
  });
}
