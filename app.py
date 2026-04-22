from flask import Flask, render_template, request, redirect, url_for, session, flash
from database import conectar

app = Flask(__name__)
app.secret_key = "1030571743"

@app.route('/')
def login():
    if 'usuario' in session:
        return redirect(url_for('inicio'))
    return render_template('login.html')

@app.route('/login_form', methods=['POST'])
def login_form():
    user_input = request.form['Usuario']
    password_input = request.form['Contraseña']

    con = conectar()
    cursor = con.cursor(dictionary=True) 
    sql = "SELECT * FROM Usuarios WHERE Usuario=%s AND Password=%s"
    cursor.execute(sql, (user_input, password_input))
    user_data = cursor.fetchone()

    if user_data:
        session['usuario'] = user_data['Usuario']
        session['rol'] = user_data['Rol']
        
        if user_data['Rol'].lower() == "administrador":
            cursor.close()
            con.close()
            return redirect(url_for('inicio'))
        else:
            sql_emp = """
                SELECT e.*, d.NombreArea 
                FROM Empleados e 
                LEFT JOIN Departamento d ON e.IdDepartamento = d.IdDepartamento
                WHERE e.DocumentoEmpleado = %s"""
            cursor.execute(sql_emp, (user_data['DocumentoEmpleado'],))
            empleado_data = cursor.fetchone()
            
            cursor.close()
            con.close()
            return render_template('panelEmple.html', emp=empleado_data)
    else:
        cursor.close()
        con.close()
        flash("Usuario o contraseña incorrectos", "danger") 
        return redirect(url_for('login'))

@app.route('/inicio')
def inicio():
    if 'usuario' not in session:
        return redirect(url_for('login'))
    
    con = conectar()
    cursor = con.cursor(dictionary=True) 
    

    cursor.execute("SELECT IdUsuario, Usuario, Rol, DocumentoEmpleado FROM Usuarios")
    usuarios_db = cursor.fetchall()
    
  
    sql_empleados = """
        SELECT e.*, d.NombreArea 
        FROM Empleados e 
        LEFT JOIN Departamento d ON e.IdDepartamento = d.IdDepartamento
    """
    cursor.execute(sql_empleados)
    empleados_db = cursor.fetchall()
    
    cursor.close()
    con.close()
    
    return render_template('index.html', usuarios=usuarios_db, empleados=empleados_db)

@app.route('/guardar_usuario', methods=['POST'])
def guardar_usuario():
    usuario = request.form['txtUsuario']
    password = request.form['txtPassword']    
    rol = request.form['txtRol']
    documento = request.form['numDocumento']

    try:
        con = conectar()
        cursor = con.cursor()
        sql = "INSERT INTO Usuarios (DocumentoEmpleado, Usuario, Password, Rol) VALUES (%s, %s, %s, %s)"
        cursor.execute(sql, (documento, usuario, password, rol))
        con.commit()
        cursor.close()
        con.close()
        flash("Usuario registrado exitosamente", "success")
    except Exception as e:
        flash(f"Error al registrar: {e}", "danger")

    return redirect(url_for('inicio'))

@app.route('/registrar_empleado', methods=['POST'])
def agregar_empleado():
    if 'usuario' not in session:
        return redirect(url_for('login'))
    
    nombreemple = request.form["txtnombre"]
    apellidoemple = request.form["txtapellido"]
    docuempleado = request.form["txtdocumento"]
    cargoemple = request.form["txtcargo"]
    Nombredearea = request.form["txtdepartamento"]
    Horasextras = int(request.form["txthoras"])
    bonificacion = float(request.form["txtbonificacion"])

    def obtener_salario_base(cargo):
        cargo = cargo.lower()
        if cargo == "gerente": return 5000000
        elif cargo == "administrador": return 3500000
        elif cargo == "contador": return 2800000
        else: return 1800000
        
    salario_base = obtener_salario_base(cargoemple)
    totalextras = Horasextras * 3000
    salariobruto = salario_base + totalextras + bonificacion
    salud = salariobruto * 0.04
    pension = salariobruto * 0.04
    salarioneto = salariobruto - salud - pension

    con = conectar()
    cursor = con.cursor()

    cursor.execute("SELECT IdDepartamento FROM Departamento WHERE NombreArea=%s", (Nombredearea,))
    resultado = cursor.fetchone()

    if resultado:
        id_area = resultado[0]
    else:
        cursor.execute("INSERT INTO Departamento (NombreArea) VALUES (%s)", (Nombredearea,))
        con.commit()
        id_area = cursor.lastrowid

    sql = """INSERT INTO Empleados 
    (DocumentoEmpleado, NombreEmpleado, ApellidoEmpleado, Cargo, SalarioB, HorasExtras, Bonificacion, Salud, Pension, SalarioNeto, IdDepartamento) 
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"""

    cursor.execute(sql, (docuempleado, nombreemple, apellidoemple, cargoemple, salario_base, Horasextras, bonificacion, salud, pension, salarioneto, id_area))

    con.commit()
    cursor.close()
    con.close()

    flash("Empleado registrado correctamente", "success")
    return redirect(url_for('inicio'))

@app.route('/eliminar_usuario/<int:id>')
def eliminar_usuario(id):
    try:
        con = conectar()
        cursor = con.cursor()
        sql = "DELETE FROM Usuarios WHERE IdUsuario = %s"
        cursor.execute(sql, (id,))
        con.commit()
        cursor.close()
        con.close()
        flash("Usuario eliminado", "warning")
    except Exception as e:
        flash(f"Error: {e}", "danger")
    return redirect(url_for('inicio'))


# -------EDITAR USUARIO ---------
@app.route('/editar_usuario/<int:id>', methods=['GET'])
def editar_usuario(id):
    if 'usuario' not in session:
        return redirect(url_for('login'))

    con = conectar()
    cursor = con.cursor(dictionary=True)

    sql1 = "SELECT * FROM Usuarios WHERE IdUsuario = %s"
    cursor.execute(sql1, (id,))
    usuario_db = cursor.fetchone()

    cursor.close()
    con.close()

    return render_template('Editar.html', usuario=usuario_db)


@app.route('/actualizar_usuario/<int:id>', methods=['POST'])
def actualizar_usuario(id):
    usuario = request.form['txtUsuario']
    password = request.form['txtPassword']
    rol = request.form['txtRol']
    documento = request.form['numDocumento']

    try:
        con = conectar()
        cursor = con.cursor(dictionary=True)
        sqla = "UPDATE Usuarios SET Usuario=%s, Password=%s, Rol=%s, DocumentoEmpleado=%s WHERE IdUsuario=%s"
        cursor.execute(sqla, (usuario, password, rol, documento, id))
        con.commit()
        cursor.close()
        con.close()
        flash("Usuario actualizado", "success")
    except Exception as e:
        print("ERROR SQL:", e)
        flash(f"Error al actualizar: {e}", "danger")

    return redirect(url_for('inicio'))


@app.route('/eliminar_empleado/<int:id>')
def eliminar_empleado(id):
    try:
        con = conectar()
        cursor = con.cursor()
        sql = "DELETE FROM Empleados WHERE IdEmpleado = %s"
        cursor.execute(sql, (id,))
        con.commit()
        cursor.close()
        con.close()
        flash("Empleado eliminado correctamente", "warning")
    except Exception as e:
        flash(f"Error al eliminar empleado: {e}", "danger")
    
    return redirect(url_for('inicio'))




@app.route('/editar_empleado/<int:id>')
def editar_empleado(id):
    if 'usuario' not in session:
        return redirect(url_for('login'))

    con = conectar()
    cursor = con.cursor(dictionary=True)

    sql = """
        SELECT e.*, d.NombreArea 
        FROM Empleados e 
        LEFT JOIN Departamento d ON e.IdDepartamento = d.IdDepartamento
        WHERE e.IdEmpleado = %s
    """
    cursor.execute(sql, (id,))
    empleado_db = cursor.fetchone()
    cursor.close()
    con.close()
    
    return render_template('Editarem.html', empleado=empleado_db)

@app.route('/actualizar_empleado/<int:id>', methods=['POST'])
def actualizar_empleado(id):
    nombre = request.form["txtnombre"]
    apellido = request.form["txtapellido"]
    cargo = request.form["txtcargo"]
    horas = int(request.form["txthoras"])
    boni = float(request.form["txtbonificacion"])
    depto = request.form["txtdepartamento"]

    cargo_low = cargo.lower()
    if cargo_low == "gerente": salario_base = 5000000
    elif cargo_low == "administrador": salario_base = 3500000
    elif cargo_low == "contador": salario_base = 2800000
    else: salario_base = 1800000
    
    totalextras = horas * 3000
    salariobruto = salario_base + totalextras + boni
    salud = salariobruto * 0.04
    pension = salariobruto * 0.04
    salarioneto = salariobruto - salud - pension

    con = conectar()
    cursor = con.cursor()

    cursor.execute("SELECT IdDepartamento FROM Departamento WHERE NombreArea=%s", (depto,))
    resultado = cursor.fetchone()
    
    if resultado:
        id_area = resultado[0]
    else:
        cursor.execute("INSERT INTO Departamento (NombreArea) VALUES (%s)", (depto,))
        con.commit()
        id_area = cursor.lastrowid

    sql_upd = """UPDATE Empleados SET 
        NombreEmpleado=%s, ApellidoEmpleado=%s, Cargo=%s, SalarioB=%s, 
        HorasExtras=%s, Bonificacion=%s, Salud=%s, Pension=%s, 
        SalarioNeto=%s, IdDepartamento=%s WHERE IdEmpleado=%s"""
    
    cursor.execute(sql_upd, (nombre, apellido, cargo, salario_base, horas, 
                            boni, salud, pension, salarioneto, id_area, id))
    con.commit()
    cursor.close()
    con.close()

    flash("Empleado actualizado correctamente", "success")
    return redirect(url_for('inicio'))

from flask import Flask, render_template, session, redirect, url_for

@app.route('/mi_perfil')
def mi_perfil():
    id_empleado = session.get('id_usuario') 
    
    if not id_empleado:
        return redirect(url_for('login'))

    con = conectar()
    cursor = con.cursor()
    
    sql = """SELECT E.NombreEmpleado, E.ApellidoEmpleado, E.Cargo, D.NombreArea, 
             E.HorasExtras, E.Bonificacion, (E.SalarioB + (E.HorasExtras * 3000) + E.Bonificacion) as Bruto, 
             E.SalarioNeto 
             FROM Empleados E 
             INNER JOIN Departamento D ON E.IdDepartamento = D.IdDepartamento 
             WHERE E.IdEmpleado = %s"""
    
    cursor.execute(sql, (id_empleado,))
    empleado = cursor.fetchone()
    cursor.close()
    con.close()

    return render_template('panelEmple.html', emp=empleado)



@app.route('/editar_perfil_empleado', methods=['GET', 'POST'])
def editar_perfil_empleado():
    if 'usuario' not in session:
        return redirect(url_for('login'))

    conn = conectar()
    cursor = conn.cursor()

    # 1. Documento del empleado
    cursor.execute("SELECT DocumentoEmpleado FROM usuarios WHERE usuario = %s", (session['usuario'],))
    res = cursor.fetchone()
    if not res: return "Error: Usuario no encontrado", 404
    documento = res[0]

    if request.method == 'POST':
        nombre   = request.form['nombre']
        apellido = request.form['apellido']
        cargo    = request.form['cargo']
        id_dept  = request.form['id_area']

        cursor.execute("""
            UPDATE empleados 
            SET NombreEmpleado=%s, ApellidoEmpleado=%s, Cargo=%s, IdDepartamento=%s 
            WHERE DocumentoEmpleado=%s
        """, (nombre, apellido, cargo, id_dept, documento))
        
        conn.commit()
        cursor.close()
        conn.close()
        flash('Datos actualizados', 'success')
        return redirect(url_for('panel_empleado'))

    # 2. Obtener datos para mostrar (GET)
    cursor.execute("SELECT * FROM empleados WHERE DocumentoEmpleado = %s", (documento,))
    empleado = cursor.fetchone()

    # IMPORTANTE: Revisa si los nombres de columna en tu tabla departamentos
    # son 'IdDepartamento' y 'NombreDepartamento'. 
    # Si te da error aquí, usa: SELECT * FROM departamentos
    try:
        cursor.execute("SELECT IdDepartamento, NombreArea FROM departamentos")
        lista_depts = cursor.fetchall()
    except:
        # Si falla, es porque las columnas se llaman distinto. 
        # Ajusta esto según lo que veas en MySQL Workbench.
        lista_depts = []

    # El índice 11 es IdDepartamento en tu tabla empleados
    dept_id_actual = empleado[11] if empleado else None

    cursor.close()
    conn.close()

    return render_template(
        'actualizaem.html',
        emp=empleado,
        departamentos=lista_depts,
        dept_actual=dept_id_actual
    )


@app.route('/salir')        
def salir():
    session.clear()
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)
