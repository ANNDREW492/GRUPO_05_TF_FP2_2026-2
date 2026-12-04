INSTRUCCIONES DE TRABAJO EN EQUIPO - GRUPO 5 (TB2)
Sistema de Gestión de Comprobantes Electrónicos - ContaSoft Perú S.A.C.

1. Instala Git. El administrador del repositorio debe invitarlos como
   colaboradores en GitHub.

2. Clona el repositorio y crea tu rama:
   git clone URL_DEL_REPOSITORIO
   cd GRUPO_05_TF_FP2_2026-2

3. Edita ÚNICAMENTE los archivos asignados a tu nombre:
   - Anndrew: excepciones.py, ui/menu.py, main.py
   - Matthew: modelos/entidades.py y modelos/comprobante.py
   - Jessica: modelos/factura.py y modelos/boleta.py
   - Jaira: patrones/factory.py y gestor/gestor_facturacion.py
   - Caro: gestor/operaciones_caja.py y tests/test_negocio.py

4. No cambies los nombres de las clases ni de los métodos definidos.

5. Guarda y sube tus cambios:
   git add tus/archivos.py
   git commit -m "Describe tus cambios"
   git push -u origin feature/tu-nombre
   o pueden usar directamente el botón de source control del lateral izquierdo de vs code

6. En GitHub, crea un Pull Request de tu rama hacia main para integrar
   los cambios.
