
// ========================================
// GET HTML ELEMENTS
// ========================================

const locationInput = document.getElementById("location");
const suggestionsBox = document.getElementById("locationSuggestions");
const searchForm = document.getElementById("propertySearchForm");
const resultsBox = document.getElementById("propertyResults");


// Store all Pune locations
let locations = [];


// ========================================
// 1. LOAD PUNE LOCATIONS
// ========================================

fetch("../backend/get_locations.php")
    .then(response => response.json())
    .then(data => {
        locations = data;
    })
    .catch(error => {
        console.error("Error loading locations:", error);
    });


// ========================================
// 2. SHOW LOCATION SUGGESTIONS
// ========================================

locationInput.addEventListener("input", function () {

    const enteredLocation = locationInput.value.trim().toLowerCase();

    suggestionsBox.innerHTML = "";

    if (enteredLocation === "") {
        return;
    }

    const matchingLocations = locations.filter(location =>
        location.toLowerCase().includes(enteredLocation)
    );

    matchingLocations.forEach(location => {

        const suggestion = document.createElement("div");

        suggestion.className = "location-suggestion";
        suggestion.textContent = location;

        suggestion.addEventListener("click", function () {

            locationInput.value = location;
            suggestionsBox.innerHTML = "";

        });

        suggestionsBox.appendChild(suggestion);

    });

});


// ========================================
// 3. SEARCH PROPERTIES
// ========================================

searchForm.addEventListener("submit", function (event) {

    event.preventDefault();

    suggestionsBox.innerHTML = "";

    const formData = new FormData(searchForm);

    resultsBox.textContent = "Searching properties...";

    fetch("../backend/search_properties.php", {
        method: "POST",
        body: formData
    })

    .then(response => {

        if (!response.ok) {
            throw new Error("Unable to search properties. Please login again.");
        }

        return response.json();

    })

    .then(properties => {

        if (properties.error) {
            throw new Error(properties.error);
        }

        displayProperties(properties);

    })

    .catch(error => {

        console.error("Search error:", error);

        resultsBox.textContent = error.message;

    });

});


// ========================================
// 4. DISPLAY PROPERTY CARDS
// ========================================

function displayProperties(properties) {

    resultsBox.innerHTML = "";

    if (!Array.isArray(properties)) {
        resultsBox.textContent = "Unable to display properties.";
        return;
    }

    if (properties.length === 0) {

        resultsBox.textContent = "No matching properties found.";

        return;
    }

    properties.forEach(property => {

        // Main property card
        const card = document.createElement("div");
        card.className = "property-card";


        // Property details section
        const details = document.createElement("div");
        details.className = "property-details";


        // Property image
        if (property.property_image) {

            const image = document.createElement("img");

            image.className = "property-image";
            image.src = "../" + property.property_image;
            image.alt = property.property_name;

            details.appendChild(image);

        }


        // Property name
        const name = document.createElement("h3");
        name.textContent = property.property_name;

        details.appendChild(name);


        // Availability
        const availability = document.createElement("span");

        availability.className = "availability-badge";
        availability.textContent = property.availability;

        details.appendChild(availability);


        // Property location
        addPropertyDetail(details, "📍 Location: ", property.location);


        // Property type
        addPropertyDetail(details, "🏠 Property Type: ", property.property_type);


        // Room type
        addPropertyDetail(details, "🛏 Room Type: ", property.room_type);


        // Monthly rent
        const rent = document.createElement("p");

        rent.className = "property-rent";
        rent.textContent = "₹" + property.monthly_rent + " / month";

        details.appendChild(rent);


        // Full address
        addPropertyDetail(details, "📌 Full Address: ", property.full_address);


        // Contact
        addPropertyDetail(details, "📞 Contact: ", property.contact);


        // Facilities
        addPropertyDetail(details, "✨ Facilities: ", property.facilities);


        // Enquiry form
        const enquiryForm = createEnquiryForm(property.accommodation_id);

        details.appendChild(enquiryForm);


        // Add details to card
        card.appendChild(details);

        resultsBox.appendChild(card);

    });

}


// ========================================
// 5. ADD PROPERTY INFORMATION
// ========================================

function addPropertyDetail(container, label, value) {

    const paragraph = document.createElement("p");

    paragraph.textContent = label + (value || "Not provided");

    container.appendChild(paragraph);

}


// ========================================
// 6. CREATE ENQUIRY FORM
// ========================================

function createEnquiryForm(accommodationId) {

    const form = document.createElement("form");

    form.className = "enquiry-form";


    // Property ID
    const propertyId = document.createElement("input");

    propertyId.type = "hidden";
    propertyId.name = "accommodation_id";
    propertyId.value = accommodationId;

    form.appendChild(propertyId);


    // Form heading
    const heading = document.createElement("h4");

    heading.textContent = "Send Enquiry";

    form.appendChild(heading);


    // Message field
    const messageGroup = document.createElement("div");

    messageGroup.className = "form-group";

    const messageLabel = document.createElement("label");

    messageLabel.textContent = "Your Message";

    const messageInput = document.createElement("textarea");

    messageInput.name = "message";
    messageInput.placeholder = "Write your enquiry here...";
    messageInput.required = true;

    messageGroup.appendChild(messageLabel);
    messageGroup.appendChild(messageInput);

    form.appendChild(messageGroup);


    // Appointment date
    const dateGroup = document.createElement("div");

    dateGroup.className = "form-group";

    const dateLabel = document.createElement("label");

    dateLabel.textContent = "Preferred Appointment Date";

    const dateInput = document.createElement("input");

    dateInput.type = "date";
    dateInput.name = "appointment_date";
    dateInput.min = getTodayDate();
    dateInput.required = true;

    dateGroup.appendChild(dateLabel);
    dateGroup.appendChild(dateInput);

    form.appendChild(dateGroup);


    // Appointment time
    const timeGroup = document.createElement("div");

    timeGroup.className = "form-group";

    const timeLabel = document.createElement("label");

    timeLabel.textContent = "Preferred Appointment Time";

    const timeInput = document.createElement("input");

    timeInput.type = "time";
    timeInput.name = "appointment_time";
    timeInput.required = true;

    timeGroup.appendChild(timeLabel);
    timeGroup.appendChild(timeInput);

    form.appendChild(timeGroup);


    // Send button
    const sendButton = document.createElement("button");

    sendButton.type = "submit";
    sendButton.textContent = "Send Enquiry";

    form.appendChild(sendButton);


    // Response message
    const responseMessage = document.createElement("p");

    responseMessage.className = "enquiry-message";

    form.appendChild(responseMessage);


    // Submit enquiry
    form.addEventListener("submit", function (event) {

        event.preventDefault();

        const enquiryData = new FormData(form);

        sendButton.disabled = true;
        sendButton.textContent = "Sending...";

        responseMessage.textContent = "";


        fetch("../backend/send_enquiry.php", {
            method: "POST",
            body: enquiryData
        })

        .then(response => response.text())

        .then(data => {

            responseMessage.textContent = data;

            if (data.toLowerCase().includes("successfully")) {

                form.reset();

            }

        })

        .catch(error => {

            console.error("Enquiry error:", error);

            responseMessage.textContent =
                "Unable to send enquiry. Please try again.";

        })

        .finally(() => {

            sendButton.disabled = false;
            sendButton.textContent = "Send Enquiry";

        });

    });


    return form;

}


// ========================================
// 7. GET TODAY'S DATE
// ========================================

function getTodayDate() {

    const today = new Date();

    const year = today.getFullYear();

    const month = String(today.getMonth() + 1).padStart(2, "0");

    const day = String(today.getDate()).padStart(2, "0");

    return `${year}-${month}-${day}`;

}


// ========================================
// 8. CLEAR FILTERS
// ========================================

searchForm.addEventListener("reset", function () {

    suggestionsBox.innerHTML = "";

    resultsBox.textContent =
        "Apply your  filters to find matching properties.";

});
