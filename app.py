
from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def index():
    datos = [
        (1, 61, 62),
        (2, 31, 32),
        (3, 162, 160),
        (4, 162, 160),
        (5, 162, 160),
        (6, 132, 130),
        (7, 132, 130),
        (8, 110, 110),
    ]

    reporte = []
    total_meta = 0
    total_reales = 0

    for hr, meta, reales in datos:
        eficiencia = round((reales / meta) * 100, 2)
        variacion = reales - meta

        total_meta += meta
        total_reales += reales

        reporte.append({
            "hr": hr,
            "meta": meta,
            "reales": reales,
            "eficiencia": eficiencia,
            "variacion": variacion
        })

    eficiencia_total = round((total_reales / total_meta) * 100, 2)
    variacion_total = total_reales - total_meta

    return render_template("index.html",
                           reporte=reporte,
                           total_meta=total_meta,
                           total_reales=total_reales,
                           eficiencia_total=eficiencia_total,
                           variacion_total=variacion_total)

if __name__ == "__main__":
    app.run(debug=True)
