// =========================================================================
// SISTEMA DE GESTION CLINICA - CENTRO QUIROPRACTICO AXIS
// =========================================================================

// --- FUNCION 1: Verificar credenciales de acceso ---
Funcion valido <- verificar_credenciales(usuario, clave)
	Definir valido Como Logico;
	Si usuario = "admin" Y clave = "axis2026" Entonces
		valido <- Verdadero;
	SiNo
		valido <- Falso;
	FinSi
FinFuncion

// --- FUNCION 2: Validar si un DNI ya existe (Busqueda Recursiva) ---
Funcion pos <- buscar_dni_recursivo(dnis, dni_buscado, indice, n)
	Definir pos Como Entero;
	Si indice > n Entonces
		pos <- 0;
	SiNo
		Si dnis[indice] = dni_buscado Entonces
			pos <- indice;
		SiNo
			pos <- buscar_dni_recursivo(dnis, dni_buscado, indice + 1, n);
		FinSi
	FinSi
FinFuncion

// --- FUNCION 3: Generar codigo unico AX-XXXX ---
Funcion codigo <- generar_codigo_unico(codigos, n)
	Definir codigo Como Caracter;
	Definir num, i Como Entero;
	Definir repetido Como Logico;
	
	Repetir
		num <- Aleatorio(1000, 9999);
		codigo <- Concatenar("AX-", ConvertirATexto(num));
		repetido <- Falso;
		Para i <- 1 Hasta n Con Paso 1 Hacer
			Si codigos[i] = codigo Entonces
				repetido <- Verdadero;
			FinSi
		FinPara
	Hasta Que NO repetido
FinFuncion

// --- FUNCION 4: Modelo matematico de costo fijo C(t) = 40 + 45t ---
Funcion total <- calcular_costo_total(num_terapias)
	Definir total, costo_diagnostico, costo_terapia Como Real;
	costo_diagnostico <- 40.0;
	costo_terapia <- 45.0;
	total <- costo_diagnostico + (num_terapias * costo_terapia);
FinFuncion

// --- FUNCION 5: Sumatoria recursiva de ingresos ---
Funcion suma <- sumar_ingresos_recursivo(costos, indice, n)
	Definir suma Como Real;
	Si indice > n Entonces
		suma <- 0;
	SiNo
		suma <- costos[indice] + sumar_ingresos_recursivo(costos, indice + 1, n);
	FinSi
FinFuncion

// --- SUBPROCESO 6: Ordenamiento Burbuja por Nombre (A-Z) ---
SubProceso ordenar_burbuja_nombre(codigos, dnis, nombres, terapias, costos, n)
	Definir i, j, aux_ter Como Entero;
	Definir aux_txt Como Caracter;
	Definir aux_cos Como Real;
	
	Para i <- 1 Hasta n - 1 Con Paso 1 Hacer
		Para j <- 1 Hasta n - i Con Paso 1 Hacer
			Si Minusculas(nombres[j]) > Minusculas(nombres[j + 1]) Entonces
				// Intercambiar codigo
				aux_txt <- codigos[j];
				codigos[j] <- codigos[j + 1];
				codigos[j + 1] <- aux_txt;
				// Intercambiar DNI
				aux_txt <- dnis[j];
				dnis[j] <- dnis[j + 1];
				dnis[j + 1] <- aux_txt;
				// Intercambiar nombre
				aux_txt <- nombres[j];
				nombres[j] <- nombres[j + 1];
				nombres[j + 1] <- aux_txt;
				// Intercambiar terapias
				aux_ter <- terapias[j];
				terapias[j] <- terapias[j + 1];
				terapias[j + 1] <- aux_ter;
				// Intercambiar costo
				aux_cos <- costos[j];
				costos[j] <- costos[j + 1];
				costos[j + 1] <- aux_cos;
			FinSi
		FinPara
	FinPara
FinSubProceso

// --- SUBPROCESO 7: Ordenamiento Seleccion por Costo (Mayor a Menor) ---
SubProceso ordenar_seleccion_costo(codigos, dnis, nombres, terapias, costos, n)
	Definir i, j, idx_max, aux_ter Como Entero;
	Definir aux_txt Como Caracter;
	Definir aux_cos Como Real;
	
	Para i <- 1 Hasta n - 1 Con Paso 1 Hacer
		idx_max <- i;
		Para j <- i + 1 Hasta n Con Paso 1 Hacer
			Si costos[j] > costos[idx_max] Entonces
				idx_max <- j;
			FinSi
		FinPara
		Si idx_max <> i Entonces
			aux_txt <- codigos[i]; codigos[i] <- codigos[idx_max]; codigos[idx_max] <- aux_txt;
			aux_txt <- dnis[i]; dnis[i] <- dnis[idx_max]; dnis[idx_max] <- aux_txt;
			aux_txt <- nombres[i]; nombres[i] <- nombres[idx_max]; nombres[idx_max] <- aux_txt;
			aux_ter <- terapias[i]; terapias[i] <- terapias[idx_max]; terapias[idx_max] <- aux_ter;
			aux_cos <- costos[i]; costos[i] <- costos[idx_max]; costos[idx_max] <- aux_cos;
		FinSi
	FinPara
FinSubProceso

// =========================================================================
// ALGORITMO PRINCIPAL
// =========================================================================
Algoritmo SistemaAxisQuiropractica
	Definir codigos, dnis, nombres Como Caracter;
	Definir terapias Como Entero;
	Definir costos Como Real;
	Definir n, opcion, i, pos, cant_terapias, intentos Como Entero;
	Definir usuario, clave, dni_nuevo, nombre_nuevo, dni_buscar Como Caracter;
	Definir acceso_ok, dni_valido Como Logico;
	Definir total_ingresos Como Real;
	
	Dimension codigos[100], dnis[100], nombres[100], terapias[100], costos[100];
	n <- 0;
	acceso_ok <- Falso;
	intentos <- 0;
	
	// --- 1. AUTENTICACION ---
	Escribir "=== CENTRO QUIROPRACTICO AXIS ===";
	Mientras NO acceso_ok Y intentos < 3 Hacer
		Escribir "Usuario: ";
		Leer usuario;
		Escribir "Contrasena: ";
		Leer clave;
		Si verificar_credenciales(usuario, clave) Entonces
			acceso_ok <- Verdadero;
			Escribir "Acceso concedido. Bienvenido.";
		SiNo
			intentos <- intentos + 1;
			Escribir "Error: Credenciales incorrectas. Intento ", intentos, " de 3.";
		FinSi
	FinMientras
	
	// --- 2. MENU PRINCIPAL ---
	Si acceso_ok Entonces
		Repetir
			Escribir "";
			Escribir "--- MENU PRINCIPAL AXIS ---";
			Escribir "1. Registrar nueva ficha clinica";
			Escribir "2. Buscar ficha por DNI (Recursivo)";
			Escribir "3. Ordenar fichas por Nombre (Burbuja)";
			Escribir "4. Ordenar fichas por Costo (Seleccion)";
			Escribir "5. Ver ingresos totales (Recursivo)";
			Escribir "6. Salir";
			Escribir "Seleccione una opcion: ";
			Leer opcion;
			
			Segun opcion Hacer
				1:
					Si n < 100 Entonces
						dni_valido <- Falso;
						Mientras NO dni_valido Hacer
							Escribir "Ingrese DNI (8 digitos): ";
							Leer dni_nuevo;
							Si Longitud(dni_nuevo) <> 8 Entonces
								Escribir "Error: El DNI debe tener exactamente 8 digitos.";
							SiNo
								Si buscar_dni_recursivo(dnis, dni_nuevo, 1, n) > 0 Entonces
									Escribir "Error: Ya existe una ficha con ese DNI.";
								SiNo
									dni_valido <- Verdadero;
								FinSi
							FinSi
						FinMientras
						
						Escribir "Ingrese nombre completo del paciente: ";
						Leer nombre_nuevo;
						
						Repetir
							Escribir "Ingrese numero de terapias (1 a 20): ";
							Leer cant_terapias;
							Si cant_terapias < 1 O cant_terapias > 20 Entonces
								Escribir "Error: Ingrese entre 1 y 20 terapias.";
							FinSi
						Hasta Que cant_terapias >= 1 Y cant_terapias <= 20
						
						n <- n + 1;
						codigos[n] <- generar_codigo_unico(codigos, n - 1);
						dnis[n] <- dni_nuevo;
						nombres[n] <- nombre_nuevo;
						terapias[n] <- cant_terapias;
						costos[n] <- calcular_costo_total(cant_terapias);
						
						Escribir "REGISTRO EXITOSO -> Codigo: ", codigos[n], " | Total: S/ ", costos[n];
					SiNo
						Escribir "Error: Limite maximo de fichas alcanzado.";
					FinSi
					
				2:
					Si n = 0 Entonces
						Escribir "No hay fichas registradas.";
					SiNo
						Escribir "Ingrese DNI a buscar: ";
						Leer dni_buscar;
						pos <- buscar_dni_recursivo(dnis, dni_buscar, 1, n);
						Si pos > 0 Entonces
							Escribir "ENCONTRADO: ", codigos[pos], " | ", nombres[pos], " | Terapias: ", terapias[pos], " | Total: S/ ", costos[pos];
						SiNo
							Escribir "No se encontro ninguna ficha con ese DNI.";
						FinSi
					FinSi
					
				3:
					Si n > 1 Entonces
						ordenar_burbuja_nombre(codigos, dnis, nombres, terapias, costos, n);
					FinSi
					Escribir "--- FICHAS ORDENADAS ALFABETICAMENTE ---";
					Para i <- 1 Hasta n Con Paso 1 Hacer
						Escribir i, ". ", codigos[i], " | ", nombres[i], " | DNI: ", dnis[i], " | S/ ", costos[i];
					FinPara
					
				4:
					Si n > 1 Entonces
						ordenar_seleccion_costo(codigos, dnis, nombres, terapias, costos, n);
					FinSi
					Escribir "--- FICHAS ORDENADAS POR COSTO (MAYOR A MENOR) ---";
					Para i <- 1 Hasta n Con Paso 1 Hacer
						Escribir i, ". ", codigos[i], " | ", nombres[i], " | S/ ", costos[i];
					FinPara
					
				5:
					total_ingresos <- sumar_ingresos_recursivo(costos, 1, n);
					Escribir "Total de fichas registradas: ", n;
					Escribir "Ingresos totales acumulados: S/ ", total_ingresos;
					
				6:
					Escribir "Cerrando sistema Axis...";
					
				De Otro Modo:
					Escribir "Opcion no valida.";
			FinSegun
		Hasta Que opcion = 6
	SiNo
		Escribir "Sistema bloqueado por exceso de intentos fallidos.";
	FinSi
FinAlgoritmo