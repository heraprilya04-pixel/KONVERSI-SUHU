
from http.server import HTTPServer, BaseHTTPRequestHandler

class Website(BaseHTTPRequestHandler):

    def do_GET(self):
        html = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>Konversi Suhu</title>
            <style>
                body {
                    font-family: Arial;
                    background: #eaf2f8;
                    text-align: center;
                    padding: 50px;
                }

                .container {
                    background: white;
                    width: 350px;
                    margin: auto;
                    padding: 25px;
                    border-radius: 12px;
                    box-shadow: 0 0 10px #bbb;
                }

                input, select, button {
                    width: 90%;
                    padding: 10px;
                    margin: 10px;
                    border-radius: 5px;
                    border: 1px solid #ccc;
                }

                button {
                    background: #2874a6;
                    color: white;
                    border: none;
                    cursor: pointer;
                }

                button:hover {
                    background: #1b4f72;
                }

                #hasil {
                    color: #2874a6;
                    font-weight: bold;
                }
            </style>
        </head>

        <body>
            <div class="container">
                <h2>Konversi Suhu</h2>
                <p>Masukkan nilai suhu yang ingin dihitung</p>

                <input type="number" id="suhu"
                    placeholder="Masukkan suhu">

                <select id="pilihan">
                    <option value="C">Celsius</option>
                    <option value="F">Fahrenheit</option>
                    <option value="R">Reamur</option>
                    <option value="K">Kelvin</option>
                </select>

                <button onclick="hitung()">Konversi Suhu</button>

                <h3>Hasil Konversi:</h3>
                <p id="hasil">Hasil akan muncul di sini</p>
            </div>

            <script>
                function hitung() {
                    let suhu = parseFloat(
                        document.getElementById("suhu").value
                    );

                    let pilihan = document.getElementById("pilihan").value;
                    let hasil = document.getElementById("hasil");

                    if (isNaN(suhu)) {
                        hasil.innerHTML = "Masukkan angka suhu terlebih dahulu!";
                        return;
                    }

                    let celsius;

                    if (pilihan == "C") {
                        celsius = suhu;
                    } else if (pilihan == "F") {
                        celsius = (suhu - 32) * 5 / 9;
                    } else if (pilihan == "R") {
                        celsius = suhu * 5 / 4;
                    } else {
                        celsius = suhu - 273.15;
                    }

                    let fahrenheit = celsius * 9 / 5 + 32;
                    let reamur = celsius * 4 / 5;
                    let kelvin = celsius + 273.15;

                    hasil.innerHTML =
                        "Celsius: " + celsius.toFixed(2) + " °C<br>" +
                        "Fahrenheit: " + fahrenheit.toFixed(2) + " °F<br>" +
                        "Reamur: " + reamur.toFixed(2) + " °R<br>" +
                        "Kelvin: " + kelvin.toFixed(2) + " K";
                }
            </script>
        </body>
        </html>
        """

        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(html.encode("utf-8"))


server = HTTPServer(("localhost", 8000), Website)

print("Website Konversi Suhu berhasil dijalankan!")
print("Buka browser: http://localhost:8000")

server.serve_forever()
