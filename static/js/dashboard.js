function formatDateDisplay(dateStr) {
    const date = new Date(dateStr + 'T00:00:00Z');
    return new Intl.DateTimeFormat('en-US', {
        weekday: 'long',
        year: 'numeric',
        month: 'long',
        day: 'numeric'
    }).format(date);
}

function handleDateChange(selectedDates, dateStr) {
    loadEvents(dateStr);
    const displaySpan = document.querySelector('.selected-date-display');
    if (displaySpan) {
        displaySpan.textContent = formatDateDisplay(dateStr);
    }
}

function loadEvents(dateStr) {
    const container = document.getElementById('events-container');
    const calendarTitle = document.getElementById('calendar-title');

    container.classList.add('is-loading');
    calendarTitle.textContent = formatDateDisplay(dateStr);

    fetch(`/api/events?date=${dateStr}`)
        .then(response => {
            if (!response.ok) {
                throw new Error('Failed to fetch events');
            }
            return response.json();
        })
        .then(data => {
            renderEvents(data.events);
        })
        .catch(error => {
            console.error('Error loading events:', error);
            container.innerHTML = `
                <div class="error-state">
                    <p>Error loading events. Please try again.</p>
                </div>
            `;
        })
        .finally(() => {
            container.classList.remove('is-loading');
        });
}

function renderEvents(events) {
    const container = document.getElementById('events-container');
    const eventCount = document.getElementById('event-count');

    if (events.length === 0) {
        container.innerHTML = `
            <div class="empty-state">
                <p>No events for this date</p>
            </div>
        `;
        eventCount.textContent = '0 events';
        return;
    }

    eventCount.textContent = `${events.length} event${events.length !== 1 ? 's' : ''}`;

    const eventCards = events.map(event => `
        <div class="event-card">
            <div class="event-time">
                <span class="time-start">${event.start_time}</span>
                <span class="time-sep">–</span>
                <span class="time-end">${event.end_time}</span>
            </div>
            <div class="event-body">
                <h3 class="event-title">${escapeHtml(event.title)}</h3>
                ${event.description ? `<p class="event-description">${escapeHtml(event.description)}</p>` : ''}
            </div>
        </div>
    `).join('');

    container.innerHTML = eventCards;
}

function escapeHtml(text) {
    const map = {
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#039;'
    };
    return text.replace(/[&<>"']/g, m => map[m]);
}

document.addEventListener('DOMContentLoaded', function () {
    flatpickr('#date-picker', {
        defaultDate: DEFAULT_DATE,
        dateFormat: 'Y-m-d',
        onChange: handleDateChange
    });

    const displaySpan = document.querySelector('.selected-date-display');
    if (displaySpan) {
        displaySpan.textContent = formatDateDisplay(DEFAULT_DATE);
    }

    loadEvents(DEFAULT_DATE);
});
