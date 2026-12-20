# Ex08 CAMU Schedule using Bootstrap
## Date:20/12/2026

## AIM:
To design a responsive and visually appealing CAMU Schedule using Bootstrap.

## DESIGN STEPS:

### Step 1:
Clone the repository from GitHub.

### Step 2:
Create Django Admin project.

### Step 3:
Create a New App under the Django Admin project.

### Step 4:
Add the Bootstrap CDN link inside the ```<head>``` section.

### Step 5:
Insert a table element with Bootstrap table classes.

### Step 6:
Construct the complete table.

### Step 7:
Add a header/footer displaying copyright information.

### Step 8:
Publish the website in the LocalHost.

## PROGRAM :

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CAMU Schedule</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body>

<nav class="navbar navbar-expand-lg navbar-dark bg-primary">
    <div class="container">
        <a class="navbar-brand fw-bold" href="#">CAMU Schedule</a>

        <button class="navbar-toggler" type="button"
            data-bs-toggle="collapse" data-bs-target="#navbarContent">
            <span class="navbar-toggler-icon"></span>
        </button>

        <div class="collapse navbar-collapse" id="navbarContent">
            <ul class="navbar-nav ms-auto">
                <li class="nav-item">
                    <a class="nav-link active" href="#">Timetable</a>
                </li>
            </ul>
        </div>
    </div>
</nav>

<main class="container my-5">
    <h2 class="text-center mb-4">Student Class Timetable</h2>

    <div class="table-responsive">
        <table class="table table-bordered table-striped table-hover text-center align-middle">

            <thead class="table-primary">
                <tr>
                    <th>Day</th>
                    <th>9:00–10:00</th>
                    <th>10:00–11:00</th>
                    <th>11:00–12:00</th>
                    <th>12:00–1:00</th>
                    <th>2:00–3:00</th>
                    <th>3:00–4:00</th>
                </tr>
            </thead>

            <tbody>
                <tr>
                    <th>Monday</th>
                    <td>Mathematics</td>
                    <td>Python</td>
                    <td>English</td>
                    <td class="table-warning">Lunch</td>
                    <td>Physics</td>
                    <td>Python Lab</td>
                </tr>

                <tr>
                    <th>Tuesday</th>
                    <td>Physics</td>
                    <td>Mathematics</td>
                    <td>Python</td>
                    <td class="table-warning">Lunch</td>
                    <td>ICT</td>
                    <td>English</td>
                </tr>

                <tr>
                    <th>Wednesday</th>
                    <td>Python</td>
                    <td>English</td>
                    <td>Mathematics</td>
                    <td class="table-warning">Lunch</td>
                    <td>Physics Lab</td>
                    <td>Physics Lab</td>
                </tr>

                <tr>
                    <th>Thursday</th>
                    <td>Mathematics</td>
                    <td>ICT</td>
                    <td>Physics</td>
                    <td class="table-warning">Lunch</td>
                    <td>Python</td>
                    <td>Library</td>
                </tr>

                <tr>
                    <th>Friday</th>
                    <td>English</td>
                    <td>Python</td>
                    <td>ICT</td>
                    <td class="table-warning">Lunch</td>
                    <td>Mathematics</td>
                    <td>Sports</td>
                </tr>
            </tbody>

        </table>
    </div>
</main>

<footer class="bg-primary text-white text-center py-3">
    <p class="mb-0">Designed by Lakshitha R</p>
</footer>

<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>

</body>
</html>
```

## OUTPUT:
<img width="1911" height="841" alt="Screenshot 2026-12-20 233907" src="https://github.com/user-attachments/assets/6b85997e-5d1c-48a0-ae03-59032a55e921" />


## RESULT:
A responsive and visually appealing CAMU Schedule web page using Bootstrap is designed successfully.
