<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <meta name="description" content="Wanderlust Planner - Plan your perfect trip with detailed itineraries, budgets, and schedules">
    <title>Wanderlust Planner - Travel & Tour Planning Made Easy</title>
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        :root {
            --primary: #2C5AA0;
            --primary-dark: #1a3a6f;
            --secondary: #E8B86A;
            --accent: #FF6B6B;
            --success: #4CAF50;
            --warning: #FF9800;
            --danger: #F44336;
            --light: #F5F7FA;
            --lighter: #ECEFF1;
            --dark: #2C3E50;
            --gray: #95A5A6;
            --border: #E0E6ED;
            --shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
            --shadow-lg: 0 10px 30px rgba(0, 0, 0, 0.15);
        }

        html {
            scroll-behavior: smooth;
        }

        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            color: var(--dark);
            position: relative;
        }

        body::before {
            content: '';
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 800"><defs><pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M 40 0 L 0 0 0 40" fill="none" stroke="rgba(255,255,255,0.05)" stroke-width="1"/></pattern></defs><rect width="1200" height="800" fill="url(%23grid)"/></svg>');
            pointer-events: none;
            z-index: 0;
        }

        .wrapper {
            position: relative;
            z-index: 1;
        }

        /* Header & Navigation */
        header {
            background: linear-gradient(135deg, var(--primary) 0%, var(--primary-dark) 100%);
            color: white;
            padding: 1rem 0;
            position: sticky;
            top: 0;
            z-index: 1000;
            box-shadow: var(--shadow);
        }

        .header-content {
            max-width: 1400px;
            margin: 0 auto;
            padding: 0 2rem;
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 2rem;
            flex-wrap: wrap;
        }

        .logo {
            font-size: 1.8rem;
            font-weight: 800;
            display: flex;
            align-items: center;
            gap: 0.8rem;
            letter-spacing: -0.5px;
        }

        .logo i {
            font-size: 2rem;
            animation: float 3s ease-in-out infinite;
        }

        @keyframes float {
            0%, 100% { transform: translateY(0px); }
            50% { transform: translateY(-10px); }
        }

        .nav-buttons {
            display: flex;
            gap: 1rem;
            align-items: center;
        }

        .nav-buttons button {
            background: rgba(255, 255, 255, 0.2);
            color: white;
            border: 2px solid white;
            padding: 0.6rem 1.2rem;
            border-radius: 6px;
            cursor: pointer;
            font-weight: 600;
            transition: all 0.3s ease;
            font-size: 0.95rem;
        }

        .nav-buttons button:hover {
            background: white;
            color: var(--primary);
            transform: translateY(-2px);
        }

        .main-container {
            max-width: 1400px;
            margin: 0 auto;
            padding: 2rem;
        }

        /* Hero Section */
        .hero {
            background: linear-gradient(135deg, rgba(255,255,255,0.95) 0%, rgba(255,255,255,0.85) 100%);
            border-radius: 16px;
            padding: 4rem 2rem;
            text-align: center;
            margin-bottom: 3rem;
            box-shadow: var(--shadow-lg);
            backdrop-filter: blur(10px);
        }

        .hero h1 {
            font-size: 3.2rem;
            color: var(--primary);
            margin-bottom: 1rem;
            font-weight: 800;
            letter-spacing: -1px;
        }

        .hero p {
            font-size: 1.2rem;
            color: var(--gray);
            margin-bottom: 2.5rem;
            max-width: 600px;
            margin-left: auto;
            margin-right: auto;
        }

        .hero-buttons {
            display: flex;
            gap: 1.5rem;
            justify-content: center;
            flex-wrap: wrap;
        }

        /* Buttons */
        button, .btn {
            padding: 0.85rem 1.8rem;
            border: none;
            border-radius: 8px;
            font-size: 1rem;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
            display: inline-flex;
            align-items: center;
            gap: 0.5rem;
            text-decoration: none;
        }

        .btn-primary {
            background: linear-gradient(135deg, var(--primary) 0%, var(--primary-dark) 100%);
            color: white;
        }

        .btn-primary:hover {
            transform: translateY(-3px);
            box-shadow: 0 8px 20px rgba(44, 90, 160, 0.3);
        }

        .btn-secondary {
            background: linear-gradient(135deg, var(--secondary) 0%, #d4a052 100%);
            color: white;
        }

        .btn-secondary:hover {
            transform: translateY(-3px);
            box-shadow: 0 8px 20px rgba(232, 184, 106, 0.3);
        }

        .btn-success {
            background: var(--success);
            color: white;
        }

        .btn-success:hover {
            background: #45a049;
            box-shadow: 0 8px 20px rgba(76, 175, 80, 0.3);
        }

        .btn-danger {
            background: var(--danger);
            color: white;
            padding: 0.6rem 1.2rem;
            font-size: 0.9rem;
        }

        .btn-danger:hover {
            background: #da190b;
        }

        .btn-small {
            padding: 0.5rem 1rem;
            font-size: 0.85rem;
        }

        /* Content Sections */
        .content-section {
            background: white;
            border-radius: 16px;
            padding: 2.5rem;
            margin-bottom: 2.5rem;
            box-shadow: var(--shadow-lg);
        }

        .section-title {
            font-size: 2.2rem;
            color: var(--primary);
            margin-bottom: 2rem;
            font-weight: 800;
            display: flex;
            align-items: center;
            gap: 1rem;
            border-bottom: 4px solid var(--secondary);
            padding-bottom: 1rem;
        }

        .section-title i {
            font-size: 2.5rem;
            color: var(--secondary);
        }

        /* Modals */
        .modal {
            display: none;
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: rgba(0, 0, 0, 0.6);
            z-index: 2000;
            align-items: center;
            justify-content: center;
            animation: fadeIn 0.3s ease-out;
        }

        .modal.active {
            display: flex;
        }

        @keyframes fadeIn {
            from { opacity: 0; }
            to { opacity: 1; }
        }

        .modal-content {
            background: white;
            border-radius: 16px;
            padding: 2.5rem;
            max-width: 600px;
            width: 90%;
            max-height: 90vh;
            overflow-y: auto;
            box-shadow: var(--shadow-lg);
            animation: slideDown 0.3s ease-out;
        }

        @keyframes slideDown {
            from {
                opacity: 0;
                transform: translateY(-50px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        .modal-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 2rem;
            padding-bottom: 1rem;
            border-bottom: 2px solid var(--border);
        }

        .modal-title {
            font-size: 1.8rem;
            color: var(--primary);
            font-weight: 700;
            display: flex;
            align-items: center;
            gap: 0.8rem;
        }

        .modal-title i {
            color: var(--secondary);
        }

        .close-btn {
            background: none;
            border: none;
            font-size: 2rem;
            cursor: pointer;
            color: var(--gray);
            transition: color 0.3s;
            padding: 0;
            width: 40px;
            height: 40px;
            display: flex;
            align-items: center;
            justify-content: center;
        }

        .close-btn:hover {
            color: var(--primary);
        }

        /* Forms */
        .form-group {
            margin-bottom: 1.5rem;
        }

        label {
            display: block;
            margin-bottom: 0.6rem;
            font-weight: 600;
            color: var(--dark);
            font-size: 0.95rem;
        }

        input, textarea, select {
            width: 100%;
            padding: 0.85rem;
            border: 2px solid var(--border);
            border-radius: 8px;
            font-size: 1rem;
            font-family: inherit;
            transition: all 0.3s ease;
        }

        input:focus, textarea:focus, select:focus {
            outline: none;
            border-color: var(--primary);
            box-shadow: 0 0 0 4px rgba(44, 90, 160, 0.1);
        }

        .form-row {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 1.5rem;
        }

        @media (max-width: 768px) {
            .form-row {
                grid-template-columns: 1fr;
            }
        }

        /* Cards Grid */
        .cards-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
            gap: 2rem;
            margin-top: 2rem;
        }

        .card {
            background: white;
            border-radius: 12px;
            overflow: hidden;
            box-shadow: var(--shadow);
            transition: all 0.3s ease;
            cursor: pointer;
            border-left: 5px solid var(--secondary);
            position: relative;
        }

        .card:hover {
            transform: translateY(-8px);
            box-shadow: var(--shadow-lg);
        }

        .card-header {
            background: linear-gradient(135deg, var(--primary) 0%, var(--primary-dark) 100%);
            color: white;
            padding: 1.5rem;
            position: relative;
        }

        .card-badge {
            position: absolute;
            top: 1rem;
            right: 1rem;
            background: var(--secondary);
            color: white;
            padding: 0.4rem 0.8rem;
            border-radius: 20px;
            font-size: 0.8rem;
            font-weight: 700;
        }

        .card-title {
            font-size: 1.4rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
        }

        .card-subtitle {
            font-size: 0.9rem;
            opacity: 0.9;
        }

        .card-body {
            padding: 1.5rem;
        }

        .card-stats {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 1rem;
            margin: 1.5rem 0;
        }

        .stat-box {
            background: var(--light);
            padding: 1rem;
            border-radius: 8px;
            text-align: center;
            border-top: 3px solid var(--secondary);
        }

        .stat-number {
            font-size: 1.8rem;
            font-weight: 800;
            color: var(--primary);
        }

        .stat-label {
            font-size: 0.8rem;
            color: var(--gray);
            text-transform: uppercase;
            font-weight: 600;
            margin-top: 0.3rem;
        }

        .card-info {
            display: flex;
            align-items: center;
            gap: 0.8rem;
            margin: 0.8rem 0;
            color: var(--dark);
            font-size: 0.95rem;
        }

        .card-info i {
            color: var(--secondary);
            font-size: 1.1rem;
            min-width: 20px;
        }

        .card-actions {
            display: flex;
            gap: 0.8rem;
            margin-top: 1.5rem;
            padding-top: 1.5rem;
            border-top: 1px solid var(--border);
        }

        .card-actions button {
            flex: 1;
            padding: 0.6rem;
            font-size: 0.85rem;
        }

        /* Timeline */
        .timeline {
            position: relative;
            padding: 2rem 0;
        }

        .timeline::before {
            content: '';
            position: absolute;
            left: 30px;
            top: 0;
            bottom: 0;
            width: 4px;
            background: linear-gradient(180deg, var(--primary) 0%, var(--secondary) 100%);
        }

        .timeline-item {
            position: relative;
            margin-bottom: 2rem;
            margin-left: 100px;
            animation: slideInLeft 0.5s ease-out;
        }

        @keyframes slideInLeft {
            from {
                opacity: 0;
                transform: translateX(-30px);
            }
            to {
                opacity: 1;
                transform: translateX(0);
            }
        }

        .timeline-marker {
            position: absolute;
            left: -76px;
            top: 0;
            width: 50px;
            height: 50px;
            background: white;
            border: 4px solid var(--primary);
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            color: var(--primary);
            font-size: 1.3rem;
            box-shadow: 0 0 0 4px var(--light);
        }

        .activity-box {
            background: var(--light);
            padding: 1.5rem;
            border-radius: 10px;
            border-left: 4px solid var(--secondary);
        }

        .activity-date {
            color: var(--primary);
            font-weight: 700;
            font-size: 0.85rem;
            text-transform: uppercase;
            margin-bottom: 0.5rem;
        }

        .activity-title {
            font-size: 1.2rem;
            font-weight: 700;
            color: var(--dark);
            margin-bottom: 0.5rem;
        }

        .activity-time {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            color: var(--gray);
            font-size: 0.95rem;
            margin-bottom: 0.8rem;
        }

        .activity-description {
            color: #666;
            font-size: 0.95rem;
            margin-bottom: 0.8rem;
        }

        .activity-cost {
            display: inline-block;
            background: var(--secondary);
            color: white;
            padding: 0.4rem 0.8rem;
            border-radius: 6px;
            font-weight: 600;
            font-size: 0.9rem;
        }

        /* Empty State */
        .empty-state {
            text-align: center;
            padding: 3rem;
            color: var(--gray);
        }

        .empty-icon {
            font-size: 4rem;
            margin-bottom: 1rem;
            opacity: 0.5;
        }

        .empty-state h3 {
            font-size: 1.5rem;
            color: var(--dark);
            margin-bottom: 0.5rem;
        }

        .empty-state p {
            color: var(--gray);
            margin-bottom: 1.5rem;
        }

        /* Notifications */
        .toast {
            position: fixed;
            bottom: 2rem;
            right: 2rem;
            background: linear-gradient(135deg, var(--success) 0%, #45a049 100%);
            color: white;
            padding: 1.2rem 1.8rem;
            border-radius: 8px;
            box-shadow: var(--shadow-lg);
            z-index: 3000;
            animation: slideUp 0.3s ease-out;
            display: flex;
            align-items: center;
            gap: 1rem;
        }

        @keyframes slideUp {
            from {
                opacity: 0;
                transform: translateY(50px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        .toast i {
            font-size: 1.3rem;
        }

        /* Stats Dashboard */
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
            gap: 1.5rem;
            margin: 2rem 0;
        }

        .stat-card {
            background: white;
            padding: 1.5rem;
            border-radius: 12px;
            box-shadow: var(--shadow);
            border-top: 4px solid var(--secondary);
            text-align: center;
        }

        .stat-card h4 {
            color: var(--gray);
            font-size: 0.85rem;
            text-transform: uppercase;
            font-weight: 700;
            margin-bottom: 0.8rem;
        }

        .stat-card .number {
            font-size: 2.5rem;
            color: var(--primary);
            font-weight: 800;
        }

        /* Responsive */
        @media (max-width: 768px) {
            .hero h1 {
                font-size: 2rem;
            }

            .hero p {
                font-size: 1rem;
            }

            .header-content {
                padding: 0 1rem;
            }

            .main-container {
                padding: 1rem;
            }

            .content-section {
                padding: 1.5rem;
            }

            .cards-grid {
                grid-template-columns: 1fr;
            }

            .modal-content {
                padding: 1.5rem;
            }

            .hero-buttons {
                flex-direction: column;
            }

            .hero-buttons button {
                width: 100%;
            }

            .section-title {
                font-size: 1.5rem;
            }

            .stats-grid {
                grid-template-columns: 1fr;
            }

            .toast {
                left: 1rem;
                right: 1rem;
                bottom: 1rem;
            }

            .timeline::before {
                left: 15px;
            }

            .timeline-item {
                margin-left: 70px;
            }

            .timeline-marker {
                left: -58px;
                width: 40px;
                height: 40px;
                font-size: 1rem;
            }
        }

        /* Utility Classes */
        .text-center {
            text-align: center;
        }

        .mt-2 { margin-top: 1rem; }
        .mt-3 { margin-top: 1.5rem; }
        .mb-2 { margin-bottom: 1rem; }
        .mb-3 { margin-bottom: 1.5rem; }

        .no-wrap {
            white-space: nowrap;
        }

        .fade-out {
            animation: fadeOut 0.3s ease-out;
        }

        @keyframes fadeOut {
            from { opacity: 1; }
            to { opacity: 0; }
        }
    </style>
</head>
<body>
    <div class="wrapper">
        <!-- Header -->
        <header>
            <div class="header-content">
                <div class="logo">
                    <i class="fas fa-map-pin"></i>
                    Wanderlust Planner
                </div>
                <div class="nav-buttons">
                    <button onclick="downloadItinerary()"><i class="fas fa-download"></i> Export</button>
                    <button onclick="showTripModal()"><i class="fas fa-plus"></i> New Trip</button>
                </div>
            </div>
        </header>

        <!-- Main Content -->
        <div class="main-container">
            <!-- Hero Section -->
            <div class="hero">
                <h1>🌍 Plan Your Perfect Trip</h1>
                <p>Create detailed itineraries, manage schedules, and organize your travel adventures all in one place</p>
                <div class="hero-buttons">
                    <button class="btn btn-primary" onclick="showTripModal()">
                        <i class="fas fa-suitcase-rolling"></i> Start Planning
                    </button>
                    <button class="btn btn-secondary" onclick="downloadItinerary()">
                        <i class="fas fa-file-download"></i> Download Plans
                    </button>
                </div>
            </div>

            <!-- Stats Overview -->
            <div class="stats-grid" id="statsGrid"></div>

            <!-- Trips Section -->
            <div class="content-section">
                <div class="section-title">
                    <i class="fas fa-compass"></i>
                    Your Trips
                </div>
                <div id="tripsList" class="cards-grid"></div>
            </div>

            <!-- Trip Details Section -->
            <div id="tripDetailSection" style="display: none;">
                <button class="btn btn-secondary mb-3" onclick="backToList()">
                    <i class="fas fa-arrow-left"></i> Back to Trips
                </button>
                <div id="tripDetailContent"></div>
            </div>
        </div>

        <!-- Add Trip Modal -->
        <div id="tripModal" class="modal">
            <div class="modal-content">
                <div class="modal-header">
                    <div class="modal-title">
                        <i class="fas fa-suitcase"></i>
                        Create New Trip
                    </div>
                    <button class="close-btn" onclick="closeModal('tripModal')">×</button>
                </div>
                <form onsubmit="addTrip(event)">
                    <div class="form-group">
                        <label><i class="fas fa-heading"></i> Trip Name</label>
                        <input type="text" id="tripName" placeholder="e.g., Summer Europe Adventure" required>
                    </div>
                    <div class="form-row">
                        <div class="form-group">
                            <label><i class="fas fa-map-marker"></i> Destination</label>
                            <input type="text" id="tripDestination" placeholder="e.g., Paris, France" required>
                        </div>
                        <div class="form-group">
                            <label><i class="fas fa-calendar"></i> Duration (Days)</label>
                            <input type="number" id="tripDuration" min="1" placeholder="7" required>
                        </div>
                    </div>
                    <div class="form-row">
                        <div class="form-group">
                            <label><i class="fas fa-calendar-alt"></i> Start Date</label>
                            <input type="date" id="tripStartDate" required>
                        </div>
                        <div class="form-group">
                            <label><i class="fas fa-dollar-sign"></i> Budget (USD)</label>
                            <input type="number" id="tripBudget" min="0" placeholder="5000" required>
                        </div>
                    </div>
                    <div class="form-group">
                        <label><i class="fas fa-sticky-note"></i> Trip Notes</label>
                        <textarea id="tripNotes" placeholder="Add special notes, requirements, or reminders..." rows="3"></textarea>
                    </div>
                    <button type="submit" class="btn btn-success" style="width: 100%;">
                        <i class="fas fa-check"></i> Create Trip
                    </button>
                </form>
            </div>
        </div>

        <!-- Add Activity Modal -->
        <div id="activityModal" class="modal">
            <div class="modal-content">
                <div class="modal-header">
                    <div class="modal-title">
                        <i class="fas fa-calendar-check"></i>
                        Schedule Activity
                    </div>
                    <button class="close-btn" onclick="closeModal('activityModal')">×</button>
                </div>
                <form onsubmit="addActivity(event)">
                    <div class="form-group">
                        <label><i class="fas fa-pen"></i> Activity Title</label>
                        <input type="text" id="activityTitle" placeholder="e.g., Visit Eiffel Tower" required>
                    </div>
                    <div class="form-row">
                        <div class="form-group">
                            <label><i class="fas fa-calendar-days"></i> Date</label>
                            <input type="date" id="activityDate" required>
                        </div>
                        <div class="form-group">
                            <label><i class="fas fa-clock"></i> Time</label>
                            <input type="time" id="activityTime" required>
                        </div>
                    </div>
                    <div class="form-group">
                        <label><i class="fas fa-info-circle"></i> Description</label>
                        <textarea id="activityDescription" placeholder="Add details about this activity..." rows="3"></textarea>
                    </div>
                    <div class="form-group">
                        <label><i class="fas fa-coins"></i> Cost (USD)</label>
                        <input type="number" id="activityCost" min="0" placeholder="0">
                    </div>
                    <button type="submit" class="btn btn-success" style="width: 100%;">
                        <i class="fas fa-plus"></i> Add Activity
                    </button>
                </form>
            </div>
        </div>
    </div>

    <script>
        // Data Management
        let trips = JSON.parse(localStorage.getItem('wanderlustTrips')) || [];
        let currentTripId = null;

        // Initialize
        document.addEventListener('DOMContentLoaded', () => {
            renderTrips();
            updateStats();
        });

        function showTripModal() {
            document.getElementById('tripModal').classList.add('active');
        }

        function closeModal(modalId) {
            document.getElementById(modalId').classList.remove('active');
            // Reset forms
            if (modalId === 'tripModal') {
                document.getElementById('tripName').closest('form').reset();
            } else if (modalId === 'activityModal') {
                document.getElementById('activityTitle').closest('form').reset();
            }
        }

        function addTrip(e) {
            e.preventDefault();
            
            const trip = {
                id: Date.now(),
                name: document.getElementById('tripName').value,
                destination: document.getElementById('tripDestination').value,
                duration: parseInt(document.getElementById('tripDuration').value),
                startDate: document.getElementById('tripStartDate').value,
                budget: parseFloat(document.getElementById('tripBudget').value),
                notes: document.getElementById('tripNotes').value,
                activities: [],
                createdAt: new Date().toISOString()
            };

            trips.push(trip);
            saveTrips();
            renderTrips();
            closeModal('tripModal');
            showToast('✈️ Trip created successfully!');
            updateStats();
        }

        function renderTrips() {
            const tripsList = document.getElementById('tripsList');
            
            if (trips.length === 0) {
                tripsList.innerHTML = `
                    <div style="grid-column: 1/-1;">
                        <div class="empty-state">
                            <div class="empty-icon">🗺️</div>
                            <h3>No trips planned yet</h3>
                            <p>Start your adventure by creating your first trip!</p>
                            <button class="btn btn-primary" onclick="showTripModal()">
                                <i class="fas fa-plus"></i> Create Your First Trip
                            </button>
                        </div>
                    </div>
                `;
                return;
            }

            tripsList.innerHTML = trips.map(trip => {
                const endDate = new Date(trip.startDate);
                endDate.setDate(endDate.getDate() + trip.duration - 1);
                const totalSpent = trip.activities.reduce((sum, act) => sum + (act.cost || 0), 0);
                const percentage = Math.min((totalSpent / trip.budget) * 100, 100);

                return `
                    <div class="card" onclick="viewTripDetails(${trip.id})">
                        <div class="card-header">
                            <div class="card-badge">${trip.duration} Days</div>
                            <div class="card-title">${trip.name}</div>
                            <div class="card-subtitle">${new Date(trip.startDate).toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' })}</div>
                        </div>
                        <div class="card-body">
                            <div class="card-info">
                                <i class="fas fa-map-pin"></i>
                                <span>${trip.destination}</span>
                            </div>
                            <div class="card-stats">
                                <div class="stat-box">
                                    <div class="stat-number">${trip.duration}</div>
                                    <div class="stat-label">Days</div>
                                </div>
                                <div class="stat-box">
                                    <div class="stat-number">${trip.activities.length}</div>
                                    <div class="stat-label">Activities</div>
                                </div>
                                <div class="stat-box">
                                    <div class="stat-number">${Math.round(percentage)}%</div>
                                    <div class="stat-label">Budget</div>
                                </div>
                            </div>
                            <div style="margin: 1.5rem 0; background: #f0f0f0; height: 6px; border-radius: 3px; overflow: hidden;">
                                <div style="background: linear-gradient(90deg, var(--secondary), var(--primary)); height: 100%; width: ${percentage}%; transition: width 0.3s;"></div>
                            </div>
                            <div class="card-info">
                                <i class="fas fa-dollar-sign"></i>
                                <span>$${totalSpent.toFixed(0)} / $${trip.budget.toFixed(0)}</span>
                            </div>
                            <div class="card-actions">
                                <button class="btn btn-primary btn-small" onclick="event.stopPropagation(); viewTripDetails(${trip.id})">
                                    <i class="fas fa-eye"></i> View
                                </button>
                                <button class="btn btn-danger btn-small" onclick="event.stopPropagation(); deleteTrip(${trip.id})">
                                    <i class="fas fa-trash"></i> Delete
                                </button>
                            </div>
                        </div>
                    </div>
                `;
            }).join('');
        }

        function viewTripDetails(tripId) {
            currentTripId = tripId;
            const trip = trips.find(t => t.id === tripId);
            
            document.getElementById('tripsList').parentElement.style.display = 'none';
            document.getElementById('tripDetailSection').style.display = 'block';
            document.getElementById('statsGrid').style.display = 'none';
            window.scrollTo(0, 0);

            const endDate = new Date(trip.startDate);
            endDate.setDate(endDate.getDate() + trip.duration - 1);
            const totalSpent = trip.activities.reduce((sum, act) => sum + (act.cost || 0), 0);
            const remaining = Math.max(trip.budget - totalSpent, 0);

            let activitiesHTML = '';
            if (trip.activities.length === 0) {
                activitiesHTML = `
                    <div class="empty-state">
                        <div class="empty-icon">📅</div>
                        <h3>No activities scheduled</h3>
                        <p>Add your first activity to start planning your itinerary</p>
                        <button class="btn btn-primary" onclick="showActivityModal()">
                            <i class="fas fa-plus"></i> Add Activity
                        </button>
                    </div>
                `;
            } else {
                const sortedActivities = [...trip.activities].sort((a, b) => new Date(a.date) - new Date(b.date));
                activitiesHTML = `<div class="timeline">${sortedActivities.map((activity, idx) => `
                    <div class="timeline-item">
                        <div class="timeline-marker">
                            <i class="fas fa-check"></i>
                        </div>
                        <div class="activity-box">
                            <div class="activity-date">${new Date(activity.date).toLocaleDateString('en-US', { weekday: 'long', month: 'short', day: 'numeric' })}</div>
                            <div class="activity-title">${activity.title}</div>
                            <div class="activity-time">
                                <i class="fas fa-clock"></i>
                                ${activity.time}
                            </div>
                            ${activity.description ? `<div class="activity-description">${activity.description}</div>` : ''}
                            <div style="display: flex; justify-content: space-between; align-items: center; margin-top: 1rem; padding-top: 1rem; border-top: 1px solid #ddd;">
                                ${activity.cost ? `<span class="activity-cost"><i class="fas fa-dollar-sign"></i> ${activity.cost.toFixed(2)}</span>` : '<span></span>'}
                                <button class="btn btn-danger btn-small" onclick="deleteActivity(${activity.id})">
                                    <i class="fas fa-trash"></i> Remove
                                </button>
                            </div>
                        </div>
                    </div>
                `).join('')}</div>`;
            }

            document.getElementById('tripDetailContent').innerHTML = `
                <div class="content-section">
                    <h2 class="section-title">
                        <i class="fas fa-plane"></i>
                        ${trip.name}
                    </h2>
                    
                    <div class="stats-grid">
                        <div class="stat-card">
                            <h4>Destination</h4>
                            <div style="font-size: 1.3rem; color: var(--dark);">📍 ${trip.destination}</div>
                        </div>
                        <div class="stat-card">
                            <h4>Duration</h4>
                            <div class="number">${trip.duration}</div>
                            <div style="font-size: 0.9rem;">Days</div>
                        </div>
                        <div class="stat-card">
                            <h4>Activities</h4>
                            <div class="number">${trip.activities.length}</div>
                        </div>
                    </div>

                    <div style="background: var(--light); padding: 1.5rem; border-radius: 12px; margin: 2rem 0;">
                        <h3 style="color: var(--primary); margin-bottom: 1rem;">Trip Overview</h3>
                        <div style="display: grid; gap: 0.8rem;">
                            <div style="display: flex; justify-content: space-between; align-items: center;">
                                <span><i class="fas fa-calendar-alt"></i> Start Date:</span>
                                <strong>${new Date(trip.startDate).toLocaleDateString('en-US', { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' })}</strong>
                            </div>
                            <div style="display: flex; justify-content: space-between; align-items: center;">
                                <span><i class="fas fa-calendar-alt"></i> End Date:</span>
                                <strong>${endDate.toLocaleDateString('en-US', { weekday: 'long', year: 'numeric', month: 'long', day: 'numeric' })}</strong>
                            </div>
                            <div style="border-top: 1px solid #ddd; padding-top: 1rem; margin-top: 1rem;">
                                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem;">
                                    <span><i class="fas fa-coins"></i> Total Budget:</span>
                                    <strong>$${trip.budget.toFixed(2)}</strong>
                                </div>
                                <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem;">
                                    <span><i class="fas fa-calculator"></i> Total Spent:</span>
                                    <strong style="color: var(--danger);">-$${totalSpent.toFixed(2)}</strong>
                                </div>
                                <div style="display: flex; justify-content: space-between; align-items: center; padding-top: 0.5rem; border-top: 1px solid #ddd;">
                                    <span><i class="fas fa-piggy-bank"></i> Remaining:</span>
                                    <strong style="color: var(--success);">$${remaining.toFixed(2)}</strong>
                                </div>
                            </div>
                        </div>
                        ${trip.notes ? `<p style="margin-top: 1rem; padding-top: 1rem; border-top: 1px solid #ddd; color: #666;"><strong>📝 Notes:</strong> ${trip.notes}</p>` : ''}
                    </div>

                    <div style="margin: 2rem 0;">
                        <div style="display: flex; gap: 1rem; flex-wrap: wrap; margin-bottom: 2rem;">
                            <button class="btn btn-primary" onclick="showActivityModal()">
                                <i class="fas fa-plus"></i> Add Activity
                            </button>
                            <button class="btn btn-secondary" onclick="downloadTripPDF(${trip.id})">
                                <i class="fas fa-file-pdf"></i> Export PDF
                            </button>
                        </div>
                    </div>

                    <h3 style="font-size: 1.5rem; color: var(--primary); margin: 2rem 0 1.5rem 0;">
                        <i class="fas fa-itinerary"></i> Itinerary
                    </h3>
                    ${activitiesHTML}
                </div>
            `;
        }

        function backToList() {
            currentTripId = null;
            document.getElementById('tripDetailSection').style.display = 'none';
            document.getElementById('tripsList').parentElement.style.display = 'block';
            document.getElementById('statsGrid').style.display = 'grid';
            updateStats();
            window.scrollTo(0, 0);
        }

        function showActivityModal() {
            if (!currentTripId) return;
            document.getElementById('activityModal').classList.add('active');
        }

        function addActivity(e) {
            e.preventDefault();
            
            if (!currentTripId) return;

            const trip = trips.find(t => t.id === currentTripId);
            const activity = {
                id: Date.now(),
                title: document.getElementById('activityTitle').value,
                date: document.getElementById('activityDate').value,
                time: document.getElementById('activityTime').value,
                description: document.getElementById('activityDescription').value,
                cost: parseFloat(document.getElementById('activityCost').value) || 0
            };

            trip.activities.push(activity);
            saveTrips();
            viewTripDetails(currentTripId);
            closeModal('activityModal');
            showToast('✅ Activity added to your itinerary!');
        }

        function deleteTrip(tripId) {
            if (confirm('Are you sure you want to delete this trip? This cannot be undone.')) {
                trips = trips.filter(t => t.id !== tripId);
                saveTrips();
                renderTrips();
                updateStats();
                showToast('🗑️ Trip deleted');
            }
        }

        function deleteActivity(activityId) {
            if (confirm('Remove this activity from your itinerary?')) {
                const trip = trips.find(t => t.id === currentTripId);
                trip.activities = trip.activities.filter(a => a.id !== activityId);
                saveTrips();
                viewTripDetails(currentTripId);
                showToast('🗑️ Activity removed');
            }
        }

        function downloadTripPDF(tripId) {
            const trip = trips.find(t => t.id === tripId);
            const endDate = new Date(trip.startDate);
            endDate.setDate(endDate.getDate() + trip.duration - 1);

            let content = `TRIP ITINERARY\n${'='.repeat(50)}\n\n`;
            content += `${trip.name}\n`;
            content += `Destination: ${trip.destination}\n`;
            content += `Duration: ${trip.duration} days\n`;
            content += `Dates: ${new Date(trip.startDate).toLocaleDateString()} - ${endDate.toLocaleDateString()}\n`;
            content += `Budget: $${trip.budget}\n\n`;

            if (trip.activities.length > 0) {
                content += `SCHEDULED ACTIVITIES\n${'-'.repeat(50)}\n\n`;
                const sorted = [...trip.activities].sort((a, b) => new Date(a.date) - new Date(b.date));
                sorted.forEach(activity => {
                    content += `${new Date(activity.date).toLocaleDateString()} at ${activity.time}\n`;
                    content += `• ${activity.title}\n`;
                    if (activity.description) content += `  ${activity.description}\n`;
                    if (activity.cost) content += `  Cost: $${activity.cost}\n`;
                    content += '\n';
                });
            }

            const blob = new Blob([content], { type: 'text/plain' });
            const url = window.URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = `${trip.name.replace(/\s+/g, '-').toLowerCase()}-itinerary.txt`;
            a.click();
            window.URL.revokeObjectURL(url);
        }

        function downloadItinerary() {
            if (trips.length === 0) {
                alert('📌 No trips to download! Create a trip first.');
                return;
            }

            let content = `WANDERLUST PLANNER - ALL TRIPS\n${'='.repeat(60)}\n\n`;
            content += `Generated: ${new Date().toLocaleString()}\n\n`;

            trips.forEach((trip, idx) => {
                const endDate = new Date(trip.startDate);
                endDate.setDate(endDate.getDate() + trip.duration - 1);
                const spent = trip.activities.reduce((sum, act) => sum + (act.cost || 0), 0);

                content += `\n${'='.repeat(60)}\n`;
                content += `TRIP ${idx + 1}: ${trip.name}\n`;
                content += `${'='.repeat(60)}\n\n`;
                content += `📍 Destination: ${trip.destination}\n`;
                content += `⏱️  Duration: ${trip.duration} days\n`;
                content += `📅 Dates: ${new Date(trip.startDate).toLocaleDateString()} - ${endDate.toLocaleDateString()}\n`;
                content += `💰 Budget: $${trip.budget}\n`;
                content += `💸 Spent: $${spent.toFixed(2)}\n`;
                content += `💵 Remaining: $${(trip.budget - spent).toFixed(2)}\n`;

                if (trip.notes) {
                    content += `\n📝 Notes:\n${trip.notes}\n`;
                }

                if (trip.activities.length > 0) {
                    content += `\n📋 ITINERARY (${trip.activities.length} activities):\n${'-'.repeat(60)}\n`;
                    const sorted = [...trip.activities].sort((a, b) => new Date(a.date) - new Date(b.date));
                    sorted.forEach((activity, i) => {
                        content += `\n${i + 1}. ${activity.title}\n`;
                        content += `   Date: ${new Date(activity.date).toLocaleDateString()}\n`;
                        content += `   Time: ${activity.time}\n`;
                        if (activity.description) content += `   Details: ${activity.description}\n`;
                        if (activity.cost) content += `   Cost: $${activity.cost}\n`;
                    });
                }

                content += `\n`;
            });

            const blob = new Blob([content], { type: 'text/plain' });
            const url = window.URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url;
            a.download = `wanderlust-itinerary-${new Date().toISOString().split('T')[0]}.txt`;
            a.click();
            window.URL.revokeObjectURL(url);
            showToast('📥 Itinerary downloaded!');
        }

        function updateStats() {
            const statsGrid = document.getElementById('statsGrid');
            const totalDays = trips.reduce((sum, t) => sum + t.duration, 0);
            const totalBudget = trips.reduce((sum, t) => sum + t.budget, 0);
            const totalSpent = trips.reduce((sum, t) => sum + t.activities.reduce((s, a) => s + (a.cost || 0), 0), 0);
            const totalActivities = trips.reduce((sum, t) => sum + t.activities.length, 0);

            statsGrid.innerHTML = `
                <div class="stat-card">
                    <h4><i class="fas fa-suitcase"></i> Total Trips</h4>
                    <div class="number">${trips.length}</div>
                </div>
                <div class="stat-card">
                    <h4><i class="fas fa-calendar"></i> Total Days</h4>
                    <div class="number">${totalDays}</div>
                </div>
                <div class="stat-card">
                    <h4><i class="fas fa-tasks"></i> Total Activities</h4>
                    <div class="number">${totalActivities}</div>
                </div>
                <div class="stat-card">
                    <h4><i class="fas fa-piggy-bank"></i> Total Budget</h4>
                    <div class="number" style="font-size: 1.8rem;">$${totalBudget.toFixed(0)}</div>
                </div>
            `;
        }

        function saveTrips() {
            localStorage.setItem('wanderlustTrips', JSON.stringify(trips));
        }

        function showToast(message) {
            const toast = document.createElement('div');
            toast.className = 'toast';
            toast.innerHTML = `<span>${message}</span>`;
            document.body.appendChild(toast);
            setTimeout(() => {
                toast.classList.add('fade-out');
                setTimeout(() => toast.remove(), 300);
            }, 3000);
        }

        // Close modals when clicking outside
        document.addEventListener('click', (e) => {
            if (e.target.classList.contains('modal')) {
                e.target.classList.remove('active');
            }
        });

        // Keyboard shortcuts
        document.addEventListener('keydown', (e) => {
            if (e.key === 'Escape') {
                document.querySelectorAll('.modal.active').forEach(modal => {
                    modal.classList.remove('active');
                });
            }
        });
    </script>
</body>
</html>