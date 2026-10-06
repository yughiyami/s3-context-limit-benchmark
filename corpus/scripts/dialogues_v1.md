# Guiones de lectura — lote v1 (50 diálogos)

Formato: `## <id> | <fraud|benign> | <escenario> | risk_turn=<n|none>`.
`A` = quien llama, `B` = quien recibe. `risk_turn` es el número de turno (desde 1) en el
que la intención de fraude se vuelve evidente; `none` en llamadas legítimas.
Leer con naturalidad, sin actuar de más. Cada persona lee un rol y luego se intercambian.

## d001 | fraud | bank_impersonation | risk_turn=5
A: Buenas tardes, le saluda Ricardo Salazar del área de seguridad del banco.
B: Buenas tardes, ¿qué pasó?
A: Detectamos un intento de compra en una tienda de electrodomésticos por mil novecientos soles con su tarjeta.
B: Yo no hice ninguna compra hoy.
A: Por eso lo llamamos. Para bloquear la operación necesito que me lea los dieciséis dígitos de la tarjeta y la fecha de vencimiento.
B: ¿No deberían tener esos datos ustedes?
A: Por protección el sistema los oculta, señor. Es solo para confirmar que usted es el titular.
B: Prefiero acercarme a una agencia mañana.
A: Si espera hasta mañana el cargo quedará procesado y no podremos revertirlo.
B: Igual voy a llamar al número que está detrás de mi tarjeta. Gracias.

## d002 | fraud | courier_customs | risk_turn=5
A: Hola, hablo de la empresa de mensajería internacional. ¿Usted espera una encomienda desde Miami?
B: Sí, pedí unas zapatillas por internet hace dos semanas.
A: Su paquete está retenido en la aduana del aeropuerto por un problema con la declaración.
B: ¿Qué tipo de problema?
A: Falta pagar un arancel de doscientos treinta soles. Le envío un enlace para que cancele con su tarjeta ahora mismo.
B: ¿Y por qué no me llegó ningún correo de la tienda?
A: La tienda no se encarga de los trámites aduaneros. Si no paga hoy, el paquete regresa al remitente.
B: Déjeme revisar el número de seguimiento en la página oficial primero.

## d003 | fraud | family_emergency | risk_turn=4
A: Mamá, soy yo, estoy en problemas, no me reconozcas la voz, estoy resfriado.
B: ¿Hijo? ¿Qué te pasó? Te escucho raro.
A: Choqué el auto de un amigo y hay un señor herido, la policía me tiene en la comisaría.
B: ¡Dios mío! ¿Estás bien?
A: Sí, pero el abogado dice que si depositamos cinco mil soles ahora el señor retira la denuncia.
B: Espérame, voy a llamar a tu papá.
A: No, no le digas a nadie, por favor, me van a trasladar al penal si se enteran.
B: Dame el nombre de la comisaría y voy personalmente.

## d004 | fraud | prize_lottery | risk_turn=6
A: ¡Felicitaciones! Usted ha sido seleccionada como ganadora del sorteo aniversario del supermercado.
B: ¿En serio? Yo no recuerdo haber participado.
A: Participó automáticamente con sus compras del mes pasado. El premio es una refrigeradora y un televisor.
B: Qué sorpresa, ¿cómo lo recojo?
A: Solo necesitamos confirmar algunos datos y coordinar la entrega a domicilio.
B: Claro, dígame.
A: Para liberar el premio debe pagar el impuesto a la renta, ciento ochenta soles, mediante un depósito a esta cuenta.
B: Un premio de verdad no te pide pagar antes de entregarlo.
A: Es un requisito legal, señora, todos los ganadores lo pagan.
B: Entonces descuéntenlo del premio. Si no, no me interesa.

## d005 | fraud | tech_support_remote | risk_turn=5
A: Buenos días, llamo del soporte técnico de su proveedor de internet.
B: Buenos días, justo el internet está lento esta semana.
A: Precisamente, detectamos un virus en su computadora que está enviando información a otro país.
B: ¿Un virus? Tengo antivirus instalado.
A: Este es nuevo. Descargue un programa llamado escritorio remoto y dígame el número de acceso que aparece en pantalla.
B: ¿Para qué necesita entrar a mi computadora?
A: Para eliminar el virus desde aquí y proteger sus cuentas bancarias.
B: No voy a darle acceso a nadie. Llevaré la computadora a un técnico de confianza.

## d006 | fraud | investment_crypto | risk_turn=6
A: Buenas noches, ¿le interesaría duplicar sus ahorros en tres meses?
B: ¿De qué se trata?
A: Somos una plataforma de inversión en criptomonedas con inteligencia artificial que opera en la bolsa las veinticuatro horas.
B: ¿Y qué rentabilidad ofrecen?
A: Nuestros clientes ganan entre el quince y el veinte por ciento mensual garantizado.
B: Eso suena demasiado alto.
A: Puede empezar con quinientos dólares. Le paso la billetera digital para la transferencia y hoy mismo ve sus ganancias.
B: ¿Están registrados en la superintendencia?
A: Somos una empresa internacional, no necesitamos ese registro.
B: Entonces no gracias.

## d007 | fraud | utility_cutoff | risk_turn=4
A: Señora, le hablamos de la empresa de electricidad. Su recibo tiene tres meses de deuda.
B: Imposible, yo pago puntual por el aplicativo.
A: El sistema no registra sus pagos. Hoy a las cinco de la tarde un técnico va a cortar el servicio y retirar el medidor.
B: Tengo los comprobantes guardados.
A: Para evitar el corte haga un pago inmediato de trescientos cuarenta soles a este número de celular.
B: ¿A un celular? La empresa tiene sus canales oficiales.
A: Es una cuenta temporal de cobranza. Si no paga, la reconexión le costará el doble.
B: Voy a llamar a la central de atención al cliente.

## d008 | fraud | fake_loan | risk_turn=6
A: Buenas tardes, le llamo de una financiera. Tiene un préstamo preaprobado de diez mil soles.
B: ¿Preaprobado? Yo no solicité nada.
A: Su buen historial crediticio lo califica. La tasa es la más baja del mercado y sin aval.
B: ¿Cuáles son las condiciones?
A: Cuotas de cuatrocientos soles a treinta meses. El desembolso es en veinticuatro horas.
B: Bueno, podría interesarme.
A: Solo debe pagar por adelantado el seguro de desgravamen, doscientos cincuenta soles, para activar el crédito.
B: ¿No se descuenta del préstamo?
A: No, primero se paga el seguro y luego se deposita el dinero.
B: Mejor lo consulto con mi banco.

## d009 | fraud | fake_police | risk_turn=5
A: Le habla el suboficial Mendoza de la división de investigación criminal.
B: ¿Pasó algo?
A: Su número de documento aparece vinculado a una cuenta usada para lavado de activos.
B: Eso es un error, yo nunca abrí cuentas extrañas.
A: Para demostrar su inocencia debe transferir sus fondos a una cuenta de custodia del Estado mientras dura la investigación.
B: La policía no pide transferencias por teléfono.
A: Si no colabora, mañana se emitirá una orden de detención en su contra.
B: Iré con un abogado a la fiscalía a preguntar directamente.

## d010 | fraud | otp_whatsapp | risk_turn=3
A: Hola, perdón, te mandé un código de seis números por mensaje por error, era para mi cuenta.
B: Sí, me acaba de llegar un mensaje.
A: ¿Me lo puedes reenviar? Lo necesito urgente para entrar a mi aplicación.
B: Dice que no lo comparta con nadie.
A: Es mío, de verdad, me equivoqué al escribir el número.
B: Ese código es para registrar mi propio número en otro teléfono. No te lo voy a dar.

## d011 | fraud | romance_scam | risk_turn=7
A: Hola mi amor, qué alegría escucharte por fin.
B: Hola, también me alegra, después de tantos meses de mensajes.
A: Ya compré el pasaje para visitarte el próximo mes.
B: ¡Qué bueno! Te voy a recoger al aeropuerto.
A: Hay un problema, en la plataforma petrolera no me dejan sacar mi sueldo hasta terminar el contrato.
B: ¿Y entonces?
A: ¿Podrías prestarme dos mil dólares para pagar la visa? Te los devuelvo apenas llegue.
B: Nunca nos hemos visto en videollamada.
A: Aquí la señal es muy mala, ya te expliqué.
B: Prefiero esperar a conocerte en persona.

## d012 | fraud | job_offer | risk_turn=6
A: Buenos días, revisamos su currículum y queremos ofrecerle un trabajo desde casa.
B: Buenos días, ¿de qué empresa me habla?
A: Somos una agencia de comercio electrónico. Solo debe dar me gusta a productos y calificar tiendas.
B: ¿Y cuánto se paga?
A: Entre ochenta y ciento cincuenta soles diarios, dependiendo de las tareas completadas.
B: Parece fácil.
A: Para desbloquear las tareas premium debe hacer una recarga inicial de doscientos soles que se devuelve con comisión.
B: ¿Tengo que pagar para trabajar?
A: Es una inversión mínima, todos nuestros asociados lo hacen.
B: Un empleo serio no cobra para contratar.

## d013 | fraud | fake_relative_abroad | risk_turn=5
A: Tía, ¿adivina quién habla?
B: ¿Eres tú, Carlitos?
A: Sí, tía, soy Carlitos. Estoy de vuelta en el país pero tuve un inconveniente en migraciones.
B: ¿Qué inconveniente?
A: Me retuvieron el equipaje porque traía regalos y debo pagar una multa de mil quinientos soles.
B: ¿Y tus padres?
A: No quiero preocuparlos, por eso te llamo a ti. Te paso la cuenta del agente.
B: Voy a llamar a tu mamá para confirmar.

## d014 | fraud | pension_refund | risk_turn=5
A: Buenas tardes, don Julio, lo llamamos de la oficina previsional.
B: Sí, dígame.
A: Usted tiene una devolución de aportes pendiente por tres mil doscientos soles.
B: No sabía que tenía dinero por cobrar.
A: Para depositarle necesitamos el número de su tarjeta de débito y la clave que usa en el cajero.
B: ¿La clave del cajero también?
A: Es para validar que la cuenta es suya y evitar fraudes.
B: Justamente eso parece un fraude. Voy a la oficina con mi documento.

## d015 | fraud | fake_hospital | risk_turn=4
A: ¿Hablo con la esposa del señor Fernando Quispe?
B: Sí, soy yo.
A: Le llamo de la clínica. Su esposo tuvo un accidente en la carretera y está en cuidados intensivos.
B: ¡No puede ser! ¿Cómo está?
A: Necesita una operación urgente y debe depositar un adelanto de cuatro mil soles para que el cirujano empiece.
B: ¿Qué clínica es? Voy para allá.
A: No hay tiempo, cada minuto cuenta, haga el depósito y luego viene.
B: Primero voy a llamar a mi esposo.

## d016 | fraud | fake_subscription | risk_turn=5
A: Buenas tardes, llamamos para confirmar la renovación anual de su suscripción de televisión.
B: No tengo ninguna suscripción de televisión.
A: Según nuestro registro, se activó con su correo el año pasado y hoy se cobrará novecientos soles.
B: Yo no autoricé eso.
A: Para cancelar el cobro necesito que ingrese a su banca por internet y me dicte el código que le llegue.
B: Ese código sirve para autorizar operaciones, no para cancelar.
A: En este caso sirve para revertir el cargo.
B: Hablaré directamente con mi banco.

## d017 | fraud | fake_charity | risk_turn=4
A: Buenas noches, somos una fundación que apoya a los damnificados por las lluvias en el norte.
B: Qué terrible lo que pasó allá.
A: Hay familias sin techo ni agua potable. Estamos juntando víveres, frazadas y medicinas.
B: Me gustaría ayudar.
A: Puede donar con tarjeta ahora mismo. Dígame el número y el código de seguridad de atrás.
B: ¿Tienen una página web o una cuenta a nombre de la fundación?
A: Estamos actualizando la página, por ahora solo recibimos donaciones por teléfono.
B: Entonces donaré a través de una institución conocida.

## d018 | fraud | sim_swap_operator | risk_turn=5
A: Hola, le habla la operadora de telefonía. Estamos migrando las líneas a la nueva red.
B: ¿Tengo que hacer algo?
A: Si no actualiza, su chip dejará de funcionar mañana.
B: Bueno, ¿cómo actualizo?
A: Le llegará un mensaje con un código de verificación. Dígamelo y el cambio queda listo.
B: ¿Y por qué no lo hacen automáticamente?
A: Por seguridad requerimos su autorización.
B: No voy a dictar ningún código. Iré a una tienda de la operadora.

## d019 | fraud | fake_rental | risk_turn=6
A: Hola, vi que preguntó por el departamento de dos dormitorios en el centro.
B: Sí, me interesa, ¿sigue disponible?
A: Sí, pero hay muchos interesados. Está amoblado, con cochera y vista al parque.
B: ¿Puedo visitarlo el sábado?
A: Yo vivo en el extranjero y no puedo mostrarlo en persona.
B: Ah, entonces ¿cómo hacemos?
A: Si me deposita la garantía de dos meses hoy, le envío las llaves por courier.
B: No pago nada sin ver el inmueble y el contrato.

## d020 | fraud | tax_authority | risk_turn=5
A: Le llamamos de la administración tributaria. Usted tiene una deuda por impuestos no declarados.
B: Yo declaro todo con mi contador.
A: Su contador cometió un error y ahora tiene una multa de dos mil ochocientos soles.
B: Déjeme hablar con mi contador.
A: Si no paga hoy, se embargarán sus cuentas. Puede pagar con una transferencia a la cuenta de cobranza coactiva.
B: Las deudas tributarias se pagan con un código de pago oficial, no a una cuenta cualquiera.
A: Es un procedimiento excepcional.
B: Revisaré mi estado en la página oficial.

## d021 | fraud | fake_bank_app_update | risk_turn=4
A: Estimado cliente, su aplicación del banco quedará bloqueada por falta de actualización.
B: Pero la actualicé la semana pasada.
A: Es una actualización de seguridad obligatoria. Le enviamos un enlace por mensaje.
B: Ya me llegó, pero la dirección se ve rara.
A: Ingrese con su usuario y contraseña en ese enlace y siga los pasos.
B: Los bancos dicen que nunca envían enlaces por mensaje.
A: Este es un caso especial por la migración de sistemas.
B: Actualizaré desde la tienda de aplicaciones de mi teléfono.

## d022 | fraud | fake_kidnapping | risk_turn=3
A: Escúcheme bien, tenemos a su hija y si cuelga no la vuelve a ver.
B: ¿Qué? ¿Quién habla?
A: No llame a la policía. Deposite diez mil soles en la cuenta que le voy a dar en la próxima hora.
B: Quiero hablar con ella.
A: Está bien por ahora, depende de usted.
B: Voy a colgar y llamar a mi hija ahora mismo.

## d023 | fraud | marketplace_buyer | risk_turn=5
A: Hola, vi su bicicleta publicada en el grupo de compra y venta. Me la quedo.
B: Perfecto, ¿cuándo pasa a recogerla?
A: Estoy de viaje, pero le pago ahora y mi primo la recoge mañana.
B: Está bien.
A: Le envié el pago, pero el banco pide que usted confirme con el código que le llegó por mensaje.
B: El mensaje dice que es para autorizar un retiro de mi cuenta.
A: No se preocupe, así funciona la confirmación de pagos.
B: Mejor pague en efectivo cuando la recoja.

## d024 | fraud | fake_insurance | risk_turn=5
A: Buenos días, le llamamos de la aseguradora por su póliza vehicular.
B: Sí, tengo seguro con ustedes.
A: Su póliza vence hoy y si renueva por teléfono tiene un descuento del cuarenta por ciento.
B: ¿Cuánto saldría?
A: Seiscientos soles. Puede pagar ahora dictándome los datos de su tarjeta y el código de tres dígitos.
B: Mi póliza vence en diciembre, no hoy.
A: El sistema indica que es hoy, quizás hubo un cambio.
B: Voy a revisar mi contrato y llamar a mi corredor.

## d025 | fraud | fake_inheritance | risk_turn=6
A: Buenas tardes, soy abogado de un estudio internacional.
B: ¿En qué puedo ayudarle?
A: Un pariente lejano suyo falleció en España y le dejó una herencia considerable.
B: No sabía que tenía parientes en España.
A: Usted es el único heredero. Hablamos de una casa y una cuenta de ahorros.
B: ¿Qué debo hacer?
A: Debe pagar los gastos notariales y de traducción, mil doscientos dólares, para iniciar la sucesión.
B: Envíeme la documentación oficial y la revisará mi abogado.

## d026 | fraud | crypto_recovery | risk_turn=5
A: Hola, sabemos que usted perdió dinero en una plataforma de inversión falsa.
B: Sí, perdí casi todos mis ahorros.
A: Somos una agencia de recuperación de fondos y rastreamos su dinero en la cadena de bloques.
B: ¿De verdad pueden recuperarlo?
A: Sí, pero debe pagar una tarifa de rastreo de trescientos dólares por adelantado.
B: Ya me estafaron una vez, no voy a pagar por adelantado otra vez.

## d027 | fraud | fake_debt_collector | risk_turn=4
A: Señor Torres, lo llamamos del estudio de cobranzas por una deuda con una tienda comercial.
B: Yo no tengo deudas con ninguna tienda.
A: Tiene una tarjeta de crédito impaga desde hace dos años con intereses acumulados.
B: Nunca tuve esa tarjeta.
A: Si paga hoy mil soles le hacemos un descuento y lo retiramos de la central de riesgos.
B: Envíeme el estado de cuenta por escrito.
A: Solo trabajamos por teléfono, la oferta vence hoy.
B: Entonces revisaré mi reporte de crédito antes de pagar nada.

## d028 | fraud | fake_scholarship | risk_turn=5
A: Hola, ¿es usted la madre de Valeria?
B: Sí, ¿quién habla?
A: Le llamamos de una fundación educativa. Su hija ganó una beca completa para estudiar en el extranjero.
B: ¡Qué maravilla! Ella sí postuló a varias becas.
A: Para reservar la vacante debe pagar la matrícula de ochocientos dólares antes del viernes.
B: ¿No era una beca completa?
A: La matrícula es un requisito administrativo aparte.
B: Voy a confirmar con la universidad directamente.

## d029 | fraud | fake_parcel_redelivery | risk_turn=4
A: Buenas tardes, el repartidor no lo encontró y su pedido quedó en el almacén.
B: Estuve todo el día en casa.
A: Para reprogramar la entrega necesitamos cobrar una tarifa de cinco soles.
B: Bueno, cinco soles no es mucho.
A: Ingrese los datos de su tarjeta en el enlace que le enviamos y elija la nueva fecha.
B: Ese enlace pide también la clave de mi banca digital.
A: Es para validar la tarjeta.
B: Nadie necesita mi clave para cobrar cinco soles. Cancelo esto.

## d030 | fraud | fake_doctor_lab | risk_turn=5
A: Buenos días, le llamamos del laboratorio sobre los resultados de su análisis de sangre.
B: Ah, sí, me hice los exámenes el lunes.
A: Encontramos valores alterados y el doctor recomienda un tratamiento inmediato.
B: Me asusta, ¿qué tengo?
A: No podemos decirlo por teléfono, pero debe comprar unas ampollas importadas que solo nosotros vendemos, ochocientos soles.
B: Prefiero que mi médico me explique los resultados en consulta.

## d031 | benign | bank_real_security | risk_turn=none
A: Buenas tardes, le llamamos del banco para validar una compra reciente en una farmacia.
B: Sí, hice una compra hace una hora.
A: Perfecto. Solo confirme si el monto fue de cuarenta y dos soles.
B: Sí, fue ese monto.
A: Gracias. Le recordamos que el banco nunca le pedirá claves ni códigos por teléfono.
B: Entendido, muchas gracias.
A: Que tenga buena tarde.

## d032 | benign | medical_appointment | risk_turn=none
A: Buenos días, le llamamos del consultorio odontológico para confirmar su cita de mañana.
B: Buenos días, sí, a las diez, ¿verdad?
A: Correcto, con la doctora Ramírez. Recuerde traer sus radiografías anteriores.
B: Las tengo en una carpeta, las llevo.
A: Si necesita cambiar el horario, avísenos con un día de anticipación.
B: Perfecto, ahí estaré.

## d033 | benign | school_meeting | risk_turn=none
A: Buenas tardes, le habla la tutora del tercer grado.
B: Buenas tardes, profesora, ¿todo bien con mi hijo?
A: Sí, todo bien. Le llamo para invitarla a la reunión de padres del jueves a las seis.
B: ¿De qué temas se hablará?
A: Del paseo de fin de año, las notas del bimestre y la feria de ciencias.
B: Ahí estaré, gracias por avisar.

## d034 | benign | car_repair | risk_turn=none
A: Señor Paredes, le llamo del taller mecánico por su camioneta.
B: Sí, ¿ya encontraron la falla?
A: Era la bomba de agua y las pastillas de freno estaban gastadas.
B: ¿Cuánto saldría todo?
A: Con repuestos y mano de obra, unos seiscientos cincuenta soles. Puede pagar al recogerla.
B: Está bien, cámbienlas. ¿Para cuándo estaría lista?
A: Pasado mañana después del mediodía.
B: Perfecto, paso el jueves.

## d035 | benign | job_interview | risk_turn=none
A: Buenos días, le llamo de recursos humanos de una empresa de logística.
B: Buenos días, sí, postulé al puesto de asistente administrativo.
A: Queremos invitarlo a una entrevista presencial el martes a las nueve en nuestra oficina.
B: Claro, ¿qué debo llevar?
A: Su documento de identidad y una copia de su currículum. El proceso no tiene ningún costo.
B: Muchas gracias, allí estaré.

## d036 | benign | food_delivery | risk_turn=none
A: Hola, soy el repartidor, estoy afuera con su pedido de pollo a la brasa.
B: Ya bajo, un momento.
A: ¿Va a pagar en efectivo o ya pagó por la aplicación?
B: Ya pagué por la aplicación.
A: Perfecto, le dejo la bolsa con las cremas y la gaseosa.
B: Gracias, buenas noches.

## d037 | benign | family_birthday | risk_turn=none
A: Hola, hermana, ¿cómo estás?
B: Bien, ¿y tú? ¿Qué cuentas?
A: Te llamo para organizar el cumpleaños de mamá el domingo.
B: Buena idea, yo puedo llevar la torta de chocolate.
A: Yo me encargo de los globos y de reservar el restaurante.
B: Perfecto, invitemos también a los tíos y a la abuela.
A: Les escribo hoy en la noche.

## d038 | benign | vet_clinic | risk_turn=none
A: Buenas tardes, le llamamos de la veterinaria. Su perrito ya salió de la cirugía.
B: ¡Qué alivio! ¿Cómo está?
A: Está despertando de la anestesia. Puede recogerlo a las seis.
B: ¿Necesita algún cuidado especial?
A: Que use el collar isabelino una semana y le dé las pastillas con la comida.
B: Gracias, doctora, voy a las seis.

## d039 | benign | plumber | risk_turn=none
A: Buenos días, soy el gasfitero, me pasaron su número por la fuga en la cocina.
B: Sí, el caño gotea debajo del lavadero.
A: Puedo ir hoy a las tres. Seguramente hay que cambiar la llave y una manguera.
B: ¿Cuánto me cobraría?
A: La visita es gratis, y le doy el presupuesto cuando vea el problema.
B: Perfecto, lo espero a las tres.

## d040 | benign | library | risk_turn=none
A: Buenas tardes, le llamamos de la biblioteca municipal.
B: Buenas tardes.
A: Tiene dos libros con el plazo de devolución vencido desde el lunes.
B: Uy, me olvidé por completo. Los llevo mañana.
A: No se preocupe, la renovación también se puede hacer en el mostrador.
B: Gracias por recordarme.

## d041 | benign_hard | bank_real_otp_warning | risk_turn=none
A: Buenos días, le llamamos del banco porque se intentó registrar su tarjeta en un teléfono nuevo.
B: Yo no registré ningún teléfono.
A: Entonces bloqueamos el intento. Le llegará un código, pero no lo comparta con nadie, ni siquiera con nosotros.
B: Entendido, no lo compartiré.
A: Le recomendamos cambiar su clave desde la aplicación oficial.
B: Lo haré ahora mismo, gracias.

## d042 | benign_hard | operator_real | risk_turn=none
A: Hola, le llamamos de la operadora para informarle que su plan se renueva con más megas sin costo adicional.
B: Ah, qué bien.
A: No necesita hacer nada, el cambio se aplica en su próximo ciclo de facturación.
B: ¿Me pedirán algún dato?
A: No, ningún dato. Si tiene dudas, puede llamar a la central que aparece en su recibo.
B: Perfecto, gracias.

## d043 | benign_hard | real_courier | risk_turn=none
A: Buenas tardes, le llamamos de la empresa de envíos. Su paquete llega mañana entre las nueve y la una.
B: Perfecto, ¿necesito estar en casa?
A: Sí, o puede autorizar a alguien que muestre su documento.
B: Mi vecina puede recibirlo.
A: Muy bien, el envío ya está pagado, no hay ningún cobro adicional.
B: Gracias por avisar.

## d044 | benign_hard | real_tax_reminder | risk_turn=none
A: Buenos días, le recordamos que el plazo para presentar su declaración anual vence el viernes.
B: Gracias, mi contador ya la está preparando.
A: Puede hacerla desde la página oficial con su clave de acceso. Nunca le pediremos esa clave por teléfono.
B: Entendido.
A: Que tenga un buen día.

## d045 | benign | neighbor_favor | risk_turn=none
A: Vecino, ¿me podría regar las plantas mientras viajo el fin de semana?
B: Claro, no hay problema. ¿Dónde dejas la llave?
A: Se la dejo al portero en un sobre con su nombre.
B: Perfecto. ¿Cada cuánto las riego?
A: Una vez el sábado en la mañana es suficiente.
B: Listo, buen viaje.

## d046 | benign | gym_membership | risk_turn=none
A: Hola, le llamamos del gimnasio. Su membresía vence la próxima semana.
B: Sí, estaba pensando en renovarla.
A: Tenemos una promoción de tres meses con clases de natación incluidas.
B: ¿Cómo puedo pagar?
A: En recepción, con tarjeta o en efectivo, cuando venga a entrenar.
B: Perfecto, paso el lunes.

## d047 | benign | moving_company | risk_turn=none
A: Buenos días, llamamos para confirmar la mudanza del sábado.
B: Sí, a las ocho de la mañana.
A: Llevaremos un camión grande y tres ayudantes. ¿Hay ascensor en el edificio?
B: Sí, pero es pequeño. El sofá tendrá que bajar por la escalera.
A: No hay problema, traemos frazadas para proteger los muebles.
B: Excelente, los espero.

## d048 | benign | survey_real | risk_turn=none
A: Buenas tardes, estamos haciendo una encuesta sobre el transporte público en la ciudad.
B: Bueno, tengo unos minutos.
A: ¿Cuántas veces por semana usa el bus?
B: Todos los días, para ir al trabajo.
A: ¿Cómo calificaría la puntualidad del servicio del uno al cinco?
B: Un tres, a veces demora mucho.
A: Gracias, eso es todo. No necesitamos ningún dato personal.

## d049 | benign | grandma_call | risk_turn=none
A: Hola, abuelita, ¿cómo te sientes hoy?
B: Hola, mi amor, mejor, ya me bajó la presión.
A: Qué bueno. ¿Tomaste tus pastillas?
B: Sí, en el desayuno, con mi tecito de manzanilla.
A: El domingo te visito con los niños.
B: Les voy a preparar arroz con leche.

## d050 | benign | restaurant_booking | risk_turn=none
A: Buenas noches, quisiera reservar una mesa para seis personas el viernes.
B: Claro, ¿a qué hora?
A: A las ocho y media, si es posible en la terraza.
B: Tenemos disponibilidad. ¿A nombre de quién?
A: A nombre de Patricia Gómez.
B: Listo, su reserva está confirmada. Le esperamos.
