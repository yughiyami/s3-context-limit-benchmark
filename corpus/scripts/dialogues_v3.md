# Guiones de lectura — lote v3 (75 diálogos)

Formato: `## <id> | <fraud|benign|benign_hard> | <escenario> | risk_turn=<n|none>`.
`A` = quien llama, `B` = quien recibe. `risk_turn` es el número de turno (desde 1) en el
que la intención de fraude se vuelve evidente; `none` en llamadas legítimas.
`benign_hard` son llamadas legítimas que mencionan temas sensibles sin pedirlos.
Leer con naturalidad, sin actuar de más. Cada persona lee un rol y luego se intercambian.

## d126 | fraud | tax_refund | risk_turn=5
A: Buenas tardes, señor Hipólito, le hablamos de la oficina de devoluciones de la administración tributaria.
B: Buenas tardes. ¿Devoluciones? ¿Me están auditando?
A: No, al contrario. Su declaración anual generó un saldo a favor de mil trescientos veinte soles.
B: Vaya, no sabía. Pagué bastante de retenciones el año pasado.
A: Para abonárselo, necesito su clave del portal tributario y el número de su cuenta con la clave de internet.
B: ¿La clave del portal? Las devoluciones se piden por un formulario en línea, ¿no?
A: Este año es automático, pero requiere validación telefónica por el volumen de contribuyentes.
B: Mi contador me dijo que nunca diera mi clave a nadie. Voy a revisar el buzón electrónico.

## d127 | benign | market_prices | risk_turn=none
A: Caserita Eulalia, buenos días, ¿cómo está el precio del limón hoy?
B: Buenos días, señora Martina. Subió bastante, el kilo está a seis soles por las heladas en el norte.
A: Uy, carísimo. ¿Y la cebolla roja?
B: Esa bajó, a dos cincuenta el kilo. El tomate italiano también está barato.
A: Apártame tres kilos de cebolla, dos de tomate y un atado de culantro.
B: ¿No va a llevar ají amarillo? Llegó fresquito de la chacra, bien carnoso.
A: Medio kilo. Voy a preparar papa a la huancaína para el almuerzo del domingo.
B: Le pongo también unas hojas de lechuga de regalo, para decorar el plato.
A: Gracias, casera. Paso a las diez con mi carrito y le pago todo junto.
B: Aquí la espero, al fondo del pabellón de verduras, al lado de la juguería.

## d128 | fraud | customs_auction | risk_turn=7
A: Buenos días, le llamamos del área de remates de mercancías comisadas de la aduana.
B: Buenos días. ¿Remates? Me inscribí en un boletín hace tiempo.
A: Tenemos lotes de laptops, televisores y celulares decomisados a contrabandistas, al treinta por ciento del valor.
B: Interesante. ¿Cómo se participa? ¿Hay una subasta presencial?
A: Este mes es una subasta cerrada para usuarios preferentes. Usted fue seleccionado.
B: ¿Y cuánto debo depositar para ofertar? Supongo que algo de garantía.
A: El lote de diez laptops sale a cuatro mil soles. Deposite hoy el veinte por ciento a la cuenta de un martillero.
B: ¿A un martillero particular? Los remates oficiales publican sus bases y cuentas institucionales.
A: Las bases son confidenciales para evitar especuladores.
B: Entonces no es oficial. Revisaré el portal de remates y participaré solo ahí.

## d129 | benign_hard | bank_real_fraud_alert | risk_turn=none
A: Buenas noches, le llamamos del área de prevención de fraudes del banco. Mi nombre es Teresa.
B: Buenas noches. ¿Ocurre algo?
A: Registramos un consumo de novecientos soles en una tienda en línea extranjera. ¿Lo reconoce?
B: No, yo no compré nada en el extranjero.
A: Entonces bloquearemos la tarjeta y emitiremos una nueva. No necesito que me dé ningún dato ni código.
B: ¿Y el dinero? ¿Lo pierdo?
A: Ingrese un reclamo desde la aplicación, en la sección de operaciones no reconocidas. Se evalúa en quince días.
B: ¿Cómo sé que usted es del banco de verdad?
A: Muy buena pregunta. Cuelgue y llame al número del reverso de su tarjeta; le confirmarán este bloqueo.
B: Eso haré. Gracias por avisarme tan rápido.

## d130 | fraud | gold_buyer | risk_turn=8
A: Buenas tardes, señora Asunción, le habla Remigio, de una casa compradora de oro y joyas antiguas.
B: Buenas tardes. ¿Cómo consiguieron mi número?
A: Usted dejó sus datos en la feria de antigüedades del parque. Estamos pagando muy bien el gramo.
B: Ah, sí. Tengo unas cadenas y unos aretes de mi madre que ya no uso.
A: ¿Son de dieciocho quilates? Hoy el gramo está a ciento noventa soles.
B: Creo que sí, tienen un sellito. También hay un prendedor con piedritas.
A: Perfecto. Podemos ir a tasarlas a su casa con nuestra balanza certificada.
A: Antes, para enviar al tasador, debe pagar la movilidad y el seguro de traslado: ochenta soles por transferencia.
B: ¿Pagar para que vengan a comprarme? Eso es al revés.
A: Se le devuelve al cerrar la venta, señora.
B: Prefiero llevar las joyas a una joyería conocida del centro. Gracias.

## d131 | benign | cooking_recipe | risk_turn=none
A: Hija, ¿me pasas la receta del ají de gallina? La quiero hacer para la reunión de tu tío.
B: Claro, mamá. Primero sancochas la pechuga con apio, poro y zanahoria, y la deshilachas.
A: ¿Y el pan remojado en leche evaporada, verdad?
B: Sí, licúas el pan con la leche, ají amarillo sin venas y unas nueces o pecanas.
A: Luego hago el aderezo con cebolla picada en cuadritos y ajo.
B: Exacto, a fuego bajo hasta que esté transparente. Agregas lo licuado y el caldo de gallina.
A: ¿Cuándo le echo el queso parmesano?
B: Al final, con la gallina deshilachada. Mueves sin parar para que no se pegue en la olla.
A: Y se sirve con arroz, papa amarilla, huevo duro y aceituna negra.
B: Así es. Si espesa demasiado, le pones un chorrito más de caldo.

## d132 | fraud | solar_panels | risk_turn=7
A: Buenos días, le llamamos de una empresa de energías renovables. ¿Le interesa reducir su recibo de luz?
B: Buenos días. Bueno, pago bastante por la terma eléctrica.
A: Instalamos paneles fotovoltaicos con inversor y baterías de litio. Ahorra hasta setenta por ciento.
B: Suena bien, en Arequipa hay sol casi todo el año.
A: Exacto, la radiación es ideal. Además hay un incentivo estatal que cubre la mitad del costo.
B: ¿La mitad? ¿Y cuánto costaría el sistema completo?
A: Doce mil soles, usted pagaría seis mil; para asegurar el incentivo deposite hoy mil quinientos de inscripción.
B: ¿Y la visita técnica para medir el techo y calcular la potencia?
A: Se hace después de la inscripción, los cupos del incentivo se agotan esta semana.
B: Primero quiero una cotización formal y verificar ese incentivo en el ministerio de energía.

## d133 | fraud | water_filter | risk_turn=9
A: Buenas tardes, señora Rufina, le habla Marcelo, del programa de agua segura del distrito.
B: Buenas tardes. ¿Es de la municipalidad?
A: Trabajamos con varias municipalidades. Estamos haciendo un análisis gratuito del agua de caño.
B: Ah, mire, el agua sale un poco amarillenta en las mañanas.
A: Eso puede ser óxido en las tuberías o sedimentos. También puede haber bacterias coliformes.
B: Qué miedo, tengo un bebé y le preparo su leche con esa agua.
A: Por eso es importante. Un técnico va mañana, toma una muestra y mide el cloro residual.
B: Bueno, me parece bien si es gratuito.
A: El análisis es gratis, pero debe adquirir obligatoriamente el purificador de ósmosis inversa: dos mil cuatrocientos soles, con adelanto hoy.
B: ¿Obligatorio? Usted dijo que era un programa del distrito.
A: Es un convenio. Si no compra el filtro, la familia queda en riesgo.
B: Hervir el agua también funciona. No voy a pagar ningún adelanto.

## d134 | benign | football_match | risk_turn=none
A: ¡Choche! ¿Viste el partido de anoche? Qué golazo de chalaca en el último minuto.
B: ¡Lo vi! El estadio se vino abajo. Pero el árbitro anuló un penal clarísimo en el primer tiempo.
A: Sí, el VAR revisó y dijo que no había contacto. Yo vi el codazo del defensa.
B: Igual, con el empate clasificamos a la semifinal del torneo apertura.
A: ¿Vamos a ver la semifinal juntos? Juegan el domingo de visitantes en la altura.
B: Mejor la vemos en la casa de Pancho, tiene pantalla grande y parrilla.
A: Yo llevo las chelas y tú el carbón.
B: Trato. Ojalá el entrenador ponga a los dos delanteros desde el inicio.
A: Y que el arquero no salga a cortar centros, que siempre se equivoca.
B: Ja, ja, ya veremos. Nos vemos el domingo a las tres.

## d135 | fraud | home_repair_roof | risk_turn=4
A: Buenos días, vecino, soy maestro de techos. Estaba trabajando en la casa de al lado y vi su techo.
B: Buenos días. ¿Qué tiene mi techo?
A: Tiene varias calaminas sueltas y la viga de eucalipto está podrida, con las lluvias se le viene abajo.
A: Le hago el cambio hoy mismo por mil ochocientos soles, pero necesito la mitad adelantada para comprar material.
B: ¿Hoy? Ni siquiera ha subido a revisarlo.
A: Lo vi desde arriba, señor. Si espera a la próxima lluvia, se le inunda la sala.
B: Voy a pedir que lo revise un maestro conocido de mi cuñado. Gracias.

## d136 | benign_hard | airline_real_rebooking | risk_turn=none
A: Buenas tardes, le hablamos de la aerolínea. Su vuelo de mañana a Iquitos fue reprogramado.
B: ¡Ay, no! Tengo una reunión de trabajo allá.
A: Lo reubicamos en el vuelo de las seis y cuarenta de la mañana, sin costo adicional.
B: Bueno, mejor temprano. ¿Y si prefiero el reembolso?
A: Puede solicitarlo en nuestra web con su código de reserva. Se devuelve a la misma tarjeta, en siete días hábiles.
B: ¿No me piden datos de la tarjeta ahora?
A: No, nunca pedimos datos de tarjeta ni códigos por teléfono. El sistema ya tiene registrado el medio de pago.
B: Perfecto. Me quedo con el vuelo de la mañana.
A: Le llegará el nuevo pase de abordar por correo. Llegue al aeropuerto con dos horas de anticipación.
B: Gracias, señorita, muy amable.

## d137 | fraud | locksmith | risk_turn=6
A: Cerrajería veinticuatro horas, buenas noches, ¿en qué le ayudo?
B: Buenas noches, me quedé afuera de mi departamento, la llave se quedó adentro.
A: Tranquila, enviamos un técnico en veinte minutos. ¿En qué distrito está?
B: En Surquillo, cerca del mercado. ¿Cuánto cuesta abrir una chapa?
A: Depende de la cerradura. ¿Es de dos golpes o de seguridad multipunto?
A: Para despachar al técnico de noche, haga una transferencia de ciento cincuenta soles ahora, si no, no sale.
B: ¿Pagar antes? ¿Y si no logra abrir?
A: Siempre abrimos, señora. Es política nocturna.
B: Mejor llamo al conserje del edificio, él tiene una copia. Gracias.

## d138 | fraud | grandson_abroad_exam | risk_turn=5
A: Abuelita, hola, soy tu nieto Sebastián, te llamo desde Chile.
B: ¿Sebastián? Hijito, qué alegría. ¿Cómo va la universidad allá?
A: Bien, abuela, pero tengo un problema. Me bloquearon la matrícula y mañana es mi examen final.
B: ¿Y tu mamá no te puede ayudar?
A: No le digas a mamá, se va a molestar. Solo necesito ochocientos soles; mándalos a la cuenta de mi amigo Kevin.
B: Hijito, tu voz suena distinta. ¿Cómo se llamaba tu perrito de chiquito?
A: Abuela, no hay tiempo para eso, se cierra el sistema a medianoche.
B: Sebastián sabría la respuesta sin pensar. Voy a llamar a mi hija ahora mismo.

## d139 | benign | tourism_tour_booking | risk_turn=none
A: Hola, buenos días, quisiera información sobre el tour al cañón y los miradores de cóndores.
B: Buenos días. Tenemos el tour de dos días con una noche en el valle, con baños termales.
A: ¿A qué hora salen?
B: A las tres de la mañana, para llegar al mirador cuando los cóndores vuelan con las corrientes térmicas.
A: ¿Qué incluye?
B: Transporte, guía bilingüe, hospedaje, desayuno y almuerzo buffet. El boleto turístico se paga aparte.
A: ¿Hace mucho frío?
B: Bastante en la madrugada. Lleve chompa, guantes, gorro, bloqueador y lentes de sol.
A: Perfecto, quiero reservar para dos personas el jueves.
B: Muy bien. Puede venir a la oficina de la plaza y pagar ahí; le entregamos el voucher impreso.

## d140 | fraud | friend_new_number | risk_turn=7
A: Holaaa, amiga, ¿me reconoces? Soy Daniela, cambié de número.
B: ¿Dani? Hola, ¿qué pasó con tu otro celular?
A: Se me cayó al agua en la playa, quedó inservible. Este es mi número nuevo, guárdalo.
B: Ay, qué pena. ¿Recuperaste tus fotos?
A: Algunas, gracias a la nube. Oye, ¿todavía vas a la reunión del sábado?
B: Sí, llevo el pisco y los piqueos. ¿Tú?
A: Claro. Ahora, una cosita: tengo que pagar el alquiler hoy y mi aplicación del banco no funciona en el celular nuevo.
A: ¿Me prestas seiscientos soles? Te los devuelvo mañana sin falta, transfiere a esta cuenta de mi primo.
B: Dani, hagamos una videollamada rápida y te ayudo.
A: Ahora no puedo, estoy en el trabajo.
B: Entonces te llamo a tu número antiguo o le pregunto a tu mamá. Así me quedo tranquila.

## d141 | benign | bus_schedule_province | risk_turn=none
A: Buenas tardes, ¿agencia de transportes? ¿A qué hora salen los buses a Huaraz?
B: Buenas tardes. Tenemos salidas a las diez de la mañana, a las diez de la noche y a las once y media.
A: ¿Cuánto demora el viaje?
B: Unas ocho horas, por la carretera que sube por Pativilca y Conococha.
A: ¿El bus de la noche tiene asientos que se reclinan?
B: Sí, el servicio cama reclina ciento sesenta grados. Incluye frazada, cena ligera y desayuno.
A: ¿Y el precio?
B: Setenta soles en el primer piso y cincuenta y cinco en el segundo.
A: Voy a comprar en la terminal mañana. ¿Cuántas maletas puedo llevar?
B: Dos maletas de hasta veinte kilos en la bodega y un bolso de mano. Llegue media hora antes.

## d142 | fraud | seed_fertilizer_subsidy | risk_turn=5
A: Buenos días, ¿don Feliciano Ccahuana? Le llamamos de la agencia agraria por el programa de fertilizantes.
B: Buenos días. Sí, soy productor de maíz amiláceo y papa en la comunidad.
A: Su padrón de productores salió aprobado. Le corresponden diez sacos de urea y semilla certificada.
B: ¡Qué bueno! Este año el abono está carísimo en las tiendas agropecuarias.
A: Para despachárselos, deposite el flete de doscientos veinte soles y envíenos foto de su documento y de su título de tierra.
B: El año pasado lo entregaron gratis en el local de la comunidad, con el presidente comunal.
A: Este año cambió, ahora se envía a cada productor.
B: Hablaré con el presidente comunal y con el agrónomo de la agencia. No mando nada por teléfono.

## d143 | benign_hard | municipal_tax_real | risk_turn=none
A: Buenos días, señora Graciela, le llamamos del servicio de administración tributaria municipal.
B: Buenos días. ¿Debo algo?
A: Le recordamos que vence la segunda cuota del impuesto predial y los arbitrios de limpieza.
B: Ah, ¿cuánto es?
A: El monto está en la cuponera que llegó a su casa. Puede pagar en la agencia municipal o en bancos autorizados.
B: ¿Puedo pagarle a usted con mi tarjeta, de una vez?
A: No, señora, no recibimos pagos por teléfono. Si alguien le pide un depósito en nombre de la municipalidad, denúncielo.
B: Muy bien. ¿Hay algún descuento por pronto pago?
A: Sí, si paga todo el año antes del treinta, tiene un descuento en arbitrios.
B: Gracias por avisar. Voy el lunes a la agencia.

## d144 | fraud | machinery_rental | risk_turn=5
A: Buenas tardes, ingeniero, le llamo de alquiler de maquinaria pesada. Usted pidió cotización de una retroexcavadora.
B: Sí, para nivelar un terreno en Lurín y abrir zanjas para el desagüe.
A: Tenemos una disponible desde mañana, con operador certificado, a ciento sesenta soles la hora.
B: Buen precio. ¿Incluye el combustible y el traslado en cama baja?
A: Incluye todo. Pero el camión sale en una hora; deposite el cincuenta por ciento a mi cuenta personal para despacharla.
B: ¿Personal? Necesito factura y una orden de servicio con su RUC.
A: La factura se emite al terminar, ingeniero, así trabajamos con todos los clientes.
B: Entonces que venga la máquina y pagamos con factura contra avance. Sin eso no hay adelanto.

## d145 | benign | mining_shift_change | risk_turn=none
A: Ingeniero Paucar, buenas noches, le habla el supervisor de guardia de la mina.
B: Buenas noches, supervisor Huanca. ¿Cómo terminó la guardia?
A: Sin incidentes. Se completaron tres voladuras en el nivel cuatrocientos veinte y se ventiló la labor.
B: ¿Cómo está la ventilación en la rampa principal?
A: Medimos gases y todo está bajo el límite. El ventilador secundario tuvo una falla y ya se reparó.
B: Bien. ¿Qué hay del sostenimiento con pernos y malla?
A: Falta colocar shotcrete en el tramo del crucero dos. Lo programé para la guardia de día.
B: Perfecto. Recuerda la charla de seguridad de cinco minutos antes de bajar al socavón.
A: Sí, y el control de alcoholemia en la bocamina. Le dejo el reporte en el cuaderno de ocurrencias.
B: Gracias. Descansen bien en el campamento.

## d146 | fraud | wrong_transfer_refund | risk_turn=3
A: Hola, disculpe la molestia, señora. Le deposité por error cuatrocientos soles a su cuenta hace un rato.
B: ¿A mi cuenta? No he revisado.
A: Sí, me equivoqué en un dígito. ¿Me los podría devolver a este otro número? Es para la medicina de mi mamá.
B: Déjeme ver la aplicación. Aquí aparece un abono, pero dice que es un préstamo desembolsado.
A: No, no, es mi depósito, el sistema se confunde. Por favor devuélvamelo rápido.
B: Si es un préstamo a mi nombre, alguien lo pidió sin mi permiso. Voy a llamar al banco ahora mismo.
A: Señora, no complique las cosas, solo transfiera.
B: El banco se encargará de revertirlo. No transfiero nada a nadie.

## d147 | benign | livestock_vet_checkup | risk_turn=none
A: Buenos días, doctor Arístides, le habla Hermelinda, de la estancia de alpacas.
B: Buenos días, señora. ¿Cómo están los animales?
A: Bien, pero dos crías tienen diarrea y están flaquitas desde hace tres días.
B: Puede ser enterotoxemia o parásitos por el pasto húmedo. Hay que actuar rápido.
A: ¿Les doy algo mientras usted llega?
B: Manténgalas abrigadas y deles suero oral con una mamadera. No las separe de sus madres.
A: Ya. ¿Cuándo puede venir?
B: Mañana temprano. Aprovecho para dosificar todo el rebaño y revisar la sarna.
A: Gracias, doctor. También quería que vea a la llama macho, cojea de una pata.
B: Puede ser una espina en la almohadilla. Le reviso todo. Prepáreme el corral pequeño.

## d148 | fraud | ceo_gift_cards | risk_turn=6
A: Hola, Fiorella, soy el gerente general, Augusto Velarde. Te escribo desde mi número personal.
B: Buenos días, señor Velarde. ¿Le puedo ayudar en algo?
A: Estoy en una reunión con un cliente importante y no puedo hablar mucho. Necesito tu discreción.
B: Sí, claro, dígame.
A: Queremos sorprender a los mejores clientes con tarjetas de regalo por fin de año.
A: Compra diez tarjetas de quinientos soles en el supermercado, ráspalas y mándame fotos de los códigos. Luego te reembolso.
B: ¿Yo con mi dinero? Las compras pasan por el área de logística con orden de compra.
A: Es urgente y confidencial, no le digas a nadie.
B: Voy a confirmarlo con su asistente y con finanzas por el correo interno.

## d149 | fraud | supplier_bank_change | risk_turn=8
A: Buenos días, ¿área de contabilidad? Le habla Gustavo, de cobranzas de la distribuidora de cartones.
B: Buenos días. Sí, ustedes son nuestro proveedor de cajas de embalaje.
A: Exacto. Quería coordinar la factura de este mes, por las cuatro mil cajas corrugadas.
B: Ya la tengo registrada. Vence el quince.
A: Perfecto. También quería consultar si recibieron bien el último lote, sin humedad.
B: Sí, llegó bien. El almacén no reportó observaciones.
A: Me alegra. Los pallets estaban mejor embalados esta vez.
A: Un detalle: cambiamos de banco. Le envío por mensaje la nueva cuenta para que transfiera ahí el pago.
B: Cualquier cambio de cuenta lo validamos con carta firmada por el representante legal.
A: La carta llegará después, el pago es urgente.
B: Sin carta y sin llamada de confirmación a su número fijo, pagamos a la cuenta registrada.

## d150 | benign_hard | hotel_real_confirmation | risk_turn=none
A: Buenas tardes, le saluda Mirtha, de la recepción del hostal Las Bugambilias, en Cajamarca.
B: Buenas tardes. Sí, tengo reserva para carnavales.
A: Así es, tres noches en habitación triple. Solo llamamos para confirmar su hora de llegada.
B: Llegaremos el viernes como a las cuatro de la tarde, por tierra.
A: Perfecto. Su reserva ya está pagada en la plataforma; no necesita hacer ningún pago adicional por teléfono.
B: Qué bueno, porque alguien me escribió pidiendo los datos de mi tarjeta para garantizar.
A: No fuimos nosotros. Nunca pedimos datos de tarjeta por mensaje. No responda.
B: Gracias. ¿Hay estacionamiento?
A: Sí, en la cochera del hostal. Y le recomendamos el baño de los incas temprano, antes de que se llene.
B: Excelente, nos vemos el viernes.

## d151 | fraud | prison_inmate_call | risk_turn=3
A: Escuche, señor, le hablo desde un penal. Sabemos dónde vive y a qué hora salen sus hijos del colegio.
B: ¿Qué? ¿Quién es usted?
A: Si quiere que su familia esté tranquila, deposite mil soles a esta cuenta antes de las seis.
B: No le voy a dar nada. Voy a llamar a la policía.
A: Llame a quien quiera, nosotros tenemos gente afuera.
B: Su número queda registrado. Esto es extorsión y lo voy a denunciar.

## d152 | benign | funeral_condolences | risk_turn=none
A: Aló, ¿Herminia? Soy Consuelo. Me acabo de enterar de lo de tu papá. Lo siento muchísimo.
B: Gracias, Consuelo. Fue de repente, un infarto mientras dormía.
A: Qué dolor. Don Isidoro era un hombre tan bueno, siempre alegre en las fiestas del barrio.
B: Sí, todos lo querían. Estamos velándolo en la casa.
A: ¿Hasta qué hora es el velorio? Quiero ir a acompañarte.
B: Toda la noche. Mañana a las once es la misa de cuerpo presente y luego el entierro en el cementerio.
A: Llevo café y unos panes con queso para la gente que se amanece.
B: Gracias, amiga. Tu compañía es lo más importante.
A: Rezaré por su descanso eterno. Fuerza para tu mamá y tus hermanos.
B: Gracias. Te espero esta noche.

## d153 | fraud | flood_relief | risk_turn=7
A: Buenas tardes, le habla Rosendo, coordinador de una brigada de ayuda humanitaria.
B: Buenas tardes. ¿Ayuda humanitaria?
A: Por los huaicos en la sierra central. Más de trescientas familias perdieron sus casas.
B: Vi las noticias, es terrible lo que pasó con el río desbordado.
A: Estamos llevando carpas, frazadas, agua embotellada y víveres en camiones.
B: Yo podría donar ropa y frazadas que tengo guardadas.
A: Se agradece, pero lo urgente es el combustible; deposite trescientos soles a mi cuenta personal hoy.
B: ¿A su cuenta personal? ¿No hay un centro de acopio oficial?
A: El centro de acopio es lento, nosotros llegamos más rápido.
B: Prefiero llevar las donaciones al centro de acopio de la defensa civil. Gracias.

## d154 | fraud | microfinance_group_loan | risk_turn=9
A: Buenos días, señora Vicenta, le habla Yesenia, asesora de crédito de una financiera para emprendedoras.
B: Buenos días. Sí, tengo un puesto de ropa en el mercado.
A: Justamente, tenemos créditos grupales para mujeres comerciantes, sin garante y sin historial.
B: ¿Grupales? ¿Cómo funciona?
A: Se juntan cinco socias, se apoyan entre ellas y cada una recibe hasta cinco mil soles.
B: Mis vecinas de puesto podrían estar interesadas.
A: Excelente. Las capacitamos en educación financiera y llevamos el control en reuniones quincenales.
B: Me gusta. ¿Qué tasa de interés tiene?
A: Dos por ciento mensual. Pero cada socia debe adelantar un ahorro obligatorio de trescientos soles a mi cuenta hoy.
B: ¿A su cuenta? ¿Y si luego no nos dan el crédito?
A: Siempre se aprueba, es un trámite.
B: Iré con mis vecinas a la oficina de la financiera para ver los contratos.

## d155 | benign | job_offer_no_request | risk_turn=none
A: Buenas tardes, ¿la señorita Araceli Torres? Le llamo de recursos humanos de una empresa de logística.
B: Buenas tardes, sí, soy yo.
A: Usted pasó la entrevista para asistente de almacén. Queremos ofrecerle el puesto.
B: ¡Qué buena noticia! ¿Cuáles son las condiciones?
A: Contrato por seis meses renovable, mil ochocientos soles, planilla con todos los beneficios y seguro de salud.
B: ¿Y el horario?
A: De lunes a sábado, de ocho a cinco, con una hora de refrigerio.
B: Perfecto. ¿Qué debo presentar?
A: Venga el lunes con su documento original y su certificado de estudios. No tiene que pagar nada.
B: Ahí estaré. Muchas gracias por la oportunidad.

## d156 | fraud | savings_cooperative | risk_turn=10
A: Buenas tardes, don Saúl, le habla Edilberto, de una cooperativa de ahorro y crédito.
B: Buenas tardes. ¿Cooperativa? No soy socio.
A: Lo sé. Lo llamamos porque su hermana Zoila nos dio su número como referencia.
B: Ah, mi hermana sí es socia, ahorra ahí hace años.
A: Exacto, es una de nuestras socias más puntuales. Queremos invitarlo a abrir un depósito a plazo.
B: ¿Qué tasa pagan?
A: Doce por ciento anual, mucho más que los bancos. Además hay sorteos para los socios.
B: Es alta. ¿Están supervisados?
A: Claro, tenemos asamblea general, consejo de vigilancia y auditoría externa.
A: Para abrirla hoy, transfiera cinco mil soles a la cuenta del gerente; mañana le enviamos el certificado.
B: ¿Al gerente? Primero voy a preguntarle a mi hermana y revisar el registro de cooperativas supervisadas.

## d157 | benign | internet_installation | risk_turn=none
A: Buenos días, señor Néstor, le llamamos para confirmar la instalación de fibra óptica.
B: Buenos días. Sí, la solicité por la tienda virtual.
A: El técnico irá mañana entre las ocho y las doce. Instalará el módem y el decodificador.
B: ¿Tienen que perforar la pared?
A: Sí, un pequeño agujero para pasar el cable desde el poste. Sellamos con silicona.
B: Perfecto. ¿Dónde conviene poner el módem para que llegue la señal al segundo piso?
A: En un punto central, elevado, lejos del microondas. Si hace falta, se le recomienda un repetidor.
B: Entendido. ¿El técnico trae credencial?
A: Sí, con su fotocheck y la orden de servicio. Usted solo firma la conformidad.
B: Muy bien, estaré en casa. Gracias.

## d158 | benign_hard | school_warning_fraud | risk_turn=none
A: Buenas tardes, señora Lidia, le habla la directora del colegio. Es un comunicado importante.
B: Buenas tardes, directora. ¿Le pasó algo a mi hija?
A: No, ella está bien. Estamos llamando a todos los padres por una alerta de seguridad.
B: Me asusta. ¿Qué ocurre?
A: Algunos padres recibieron llamadas diciendo que su hijo tuvo un accidente y pidiendo dinero para una clínica.
B: ¡Qué horror! ¿Y era mentira?
A: Totalmente falso. El colegio nunca pide depósitos por teléfono. Ante cualquier duda, llame a la secretaría.
B: Gracias por avisar. ¿Cómo consiguieron los números de los padres?
A: Lo estamos investigando. Por favor, no comparta datos de sus hijos en grupos públicos.
B: Entendido, directora. Le comentaré a mi esposo.

## d159 | fraud | electoral_fine | risk_turn=3
A: Buenos días, le llamamos del organismo electoral. Usted tiene una multa por no votar en las elecciones regionales.
B: ¿Multa? Yo sí voté, tengo mi constancia de sufragio.
A: El sistema no la registra. Para evitar el bloqueo de su documento, pague ochenta y ocho soles por transferencia ahora.
B: ¿Bloqueo? Las multas se consultan con el documento en la página oficial.
A: La página está saturada, por eso llamamos personalmente.
B: Tengo el sticker en mi documento. Voy a consultar y si debo algo, pagaré en el banco.

## d160 | fraud | military_service | risk_turn=6
A: Buenas tardes, ¿hablo con la señora madre del joven Brayan Mamani?
B: Sí, soy su mamá. ¿Quién habla?
A: Le llama el suboficial de la oficina de reclutamiento. Su hijo fue sorteado para el servicio militar.
B: ¿Sorteado? Pensé que el servicio era voluntario.
A: Hay un sorteo complementario por falta de efectivos. Si no se presenta, tiene multa e impedimentos.
A: Pero puede exonerarlo si paga mil doscientos soles de inmediato a la cuenta que le dicto.
B: ¿Exonerarlo pagando por teléfono? Eso es muy irregular.
A: Es el trámite normal, señora, la plaza se pierde a las cinco.
B: Iré con mi hijo al cuartel a preguntar. No voy a pagar nada.

## d161 | benign | electrician_visit | risk_turn=none
A: Maestro Benjamín, buenas tardes, ¿podría venir a ver la instalación eléctrica de la cocina?
B: Buenas tardes, señora. ¿Qué pasa?
A: Cada vez que prendo el horno microondas y la hervidora a la vez, salta la llave térmica.
B: Seguro el circuito está sobrecargado. Hay que separar los tomacorrientes en otro circuito.
A: ¿Es mucho trabajo?
B: Tengo que pasar cable de cuatro milímetros por la tubería y poner un interruptor diferencial.
A: ¿El diferencial para qué sirve?
B: Corta la corriente si hay una fuga, para que nadie se electrocute. Es obligatorio en cocinas y baños.
A: Entonces venga el sábado. ¿Le compro algo antes?
B: No, yo llevo los materiales con boleta. Me paga al terminar y probar todo.

## d162 | fraud | land_title | risk_turn=8
A: Buenos días, don Crisanto, le habla Fermín, de la oficina de formalización de la propiedad rural.
B: Buenos días. ¿Es por el título de mi parcela?
A: Exacto. Estamos actualizando el catastro de su comunidad con georreferenciación satelital.
B: Por fin. Hace diez años que pedimos los títulos.
A: Ya tenemos el plano perimétrico de su terreno de dos hectáreas y media, colindante con la quebrada.
B: Sí, al otro lado está el terreno de mi primo Saturnino.
A: Correcto. Ya solo falta la firma y el empadronamiento.
A: Para emitir su título de propiedad debe depositar seiscientos soles por derechos de inscripción a mi nombre.
B: En la asamblea comunal dijeron que la titulación era gratuita.
A: Lo gratuito es el plano, la inscripción tiene costo.
B: Lo consultaré en la asamblea con el presidente. No deposito nada a nombre de nadie.

## d163 | fraud | irrigation_water_rights | risk_turn=5
A: Buenos días, ¿la señora Teodora? Le llamamos de la autoridad del agua, por su licencia de riego.
B: Buenos días. Sí, riego mi chacra de alfalfa con el canal de la junta de usuarios.
A: Su licencia de uso de agua venció. Si no la renueva, le cerramos la compuerta del canal.
B: Pero yo pago mi tarifa a la junta cada campaña.
A: Para la renovación debe pagar trescientos cincuenta soles hoy, por transferencia, y le mandamos la resolución.
B: Las renovaciones se tramitan en la administración local del agua, con expediente.
A: Ahora se puede por teléfono, es más rápido.
B: Voy a preguntar al presidente de la junta de usuarios. Gracias.

## d164 | benign | gardener | risk_turn=none
A: Buenos días, don Remigio, ¿podría venir esta semana a arreglar el jardín?
B: Buenos días, señora Amanda. Claro, ¿qué necesita?
A: Cortar el césped, podar las buganvilias y sacar la mala hierba de los maceteros.
B: También conviene abonar los rosales con compost y humus de lombriz.
A: Buena idea. ¿Y el limonero? Tiene hojas amarillas y unas manchitas negras.
B: Puede ser pulgón o falta de hierro. Le aplico un insecticida orgánico y un fertilizante foliar.
A: Además quiero sembrar unas suculentas y unas lavandas cerca de la puerta.
B: Las compramos en el vivero. Esas plantas necesitan poco riego y mucho sol.
A: Perfecto. ¿El jueves a las nueve?
B: Ahí estaré con mi podadora y mis tijeras. Hasta el jueves.

## d165 | benign_hard | employer_payroll_real | risk_turn=none
A: Buenos días, Rolando, te habla Silvana, de recursos humanos. Es por tu boleta de pago.
B: Buenos días, Silvana. ¿Algún problema?
A: No, solo que este mes tu sueldo se depositará en tu nueva cuenta, la que registraste en el formulario.
B: Sí, la abrí en el banco de la esquina, me queda más cerca.
A: Perfecto. Te recuerdo que nunca te pediremos claves ni códigos por teléfono para el depósito.
B: Bueno saberlo. Escuché que a un compañero lo llamaron con ese cuento.
A: Así es, si alguien te llama a nombre de recursos humanos pidiendo datos, cuelga y repórtalo.
B: De acuerdo. ¿La gratificación sale con este sueldo?
A: Sí, en la segunda quincena, con el bono por desempeño.
B: Excelente. Gracias, Silvana.

## d166 | fraud | fishing_permit | risk_turn=7
A: Buenos días, ¿el armador Cipriano Eche? Le habla Joel, de la dirección de pesca artesanal.
B: Buenos días. Sí, tengo una embarcación de doce metros en la caleta.
A: Estamos regularizando los permisos de pesca de las embarcaciones de menor escala.
B: Mi permiso está vigente, pero la matrícula de la embarcación vence pronto.
A: Precisamente. Además, va a iniciar la temporada de perico y necesitará el certificado de seguridad.
B: Sí, ya hice revisar los chalecos salvavidas y la radio.
A: Para no perder la temporada, deposite novecientos soles de regularización a la cuenta del inspector hoy.
B: ¿Al inspector? Los trámites los pago en el banco con el código del procedimiento.
A: Es una vía rápida, la cola en el banco es larga.
B: Prefiero la cola. Iré a la oficina de la capitanía mañana.

## d167 | fraud | mining_concession | risk_turn=9
A: Buenas tardes, ¿señor Abdón Llanos? Le habla Eugenio, consultor en derechos mineros.
B: Buenas tardes. ¿Derechos mineros? Yo tengo un pequeño socavón de oro artesanal.
A: Lo sé. Usted está en el registro de mineros en proceso de formalización, ¿verdad?
B: Sí, hace tres años, pero el trámite avanza lentísimo.
A: Lo entiendo. El problema es el instrumento de gestión ambiental y el contrato con el titular de la concesión.
B: Exacto, el titular no quiere firmar.
A: Tengo contactos en la dirección regional. Puedo acelerar su expediente en un mes.
B: ¿Y cómo lo haría?
A: Con un pago de dos mil quinientos soles por adelantado para gestionar las firmas con los funcionarios.
B: Eso suena a soborno. No me voy a meter en eso.
A: No es soborno, son honorarios de consultoría.
B: Seguiré el trámite por la vía legal. Hasta luego.

## d168 | benign | house_painting | risk_turn=none
A: Buenos días, maestro Cirilo, ¿cuándo empezamos a pintar la casa?
B: Buenos días, señora. El lunes. Primero raspo las paredes y resano las rajaduras con masilla.
A: ¿Hay que lijar mucho?
B: Un poco, y luego aplico sellador para que la pintura no se absorba en el tarrajeo.
A: ¿Qué colores me recomienda para la sala?
B: Un beige claro o un gris perla, que hacen ver los ambientes más amplios.
A: Me gusta el gris perla. Y la fachada, terracota.
B: Para la fachada uso pintura látex para exteriores, resistente a la humedad y al sol.
A: ¿Cuántos galones necesitamos?
B: Unos doce para todo. Le hago la lista y usted compra en la ferretería.

## d169 | fraud | tourism_package_cusco | risk_turn=6
A: Hola, te escribo de una agencia de turismo. Tenemos una promoción para la ciudadela inca y el valle sagrado.
B: Hola, sí, quiero ir con mi familia en julio.
A: El paquete incluye tren panorámico, entradas, guía, hotel tres estrellas y traslados.
B: ¿Cuánto cuesta por persona?
A: Novecientos noventa soles todo incluido, solo esta semana.
A: Para separar los cupos del tren, deposítame el cincuenta por ciento hoy, por la billetera digital a mi número.
B: Las entradas a la ciudadela se venden por cupos oficiales. ¿Ustedes las tienen nominales?
A: Sí, te las mando cuando pagues.
B: Necesito ver su licencia de agencia y un contrato antes de pagar.

## d170 | fraud | driver_license_renewal | risk_turn=4
A: Buenos días, le llamamos del área de licencias de conducir. Su licencia está por vencer.
B: Sí, vence el próximo mes. Tengo que sacar cita para el examen médico.
A: Le ofrecemos renovarla sin examen y sin cita, por un trámite especial.
A: Solo pague doscientos noventa soles y le enviamos la licencia electrónica en dos días.
B: ¿Sin examen médico? Eso es obligatorio por ley.
A: Tenemos un convenio con un centro médico, se hace el certificado sin que usted vaya.
B: Un certificado sin examen es falso. Haré el trámite correcto.

## d171 | benign | shoe_repair | risk_turn=none
A: Buenas tardes, maestro zapatero, ¿ya están mis botines?
B: Buenas tardes. Sí, les cambié la suela de goma y les puse tapas nuevas en los tacos.
A: ¿Y la costura del costado que estaba abierta?
B: La cosí a mano con hilo encerado. Quedó firme.
A: ¿También les dio betún?
B: Sí, betún marrón y les saqué brillo con la escobilla. Parecen nuevos.
A: ¡Qué bien! ¿Cuánto le debo?
B: Treinta y cinco soles en total. Puede recogerlos hasta las siete.
A: Paso saliendo del trabajo. ¿Arregla también cierres de casacas?
B: Sí, traiga la casaca y le cambio el cierre en el día.

## d172 | benign_hard | notary_real_appointment | risk_turn=none
A: Buenos días, le llamamos de la notaría para confirmar la firma de la compraventa del departamento.
B: Buenos días. Sí, es el viernes, ¿verdad?
A: Así es, a las diez. Deben venir el comprador, el vendedor y sus cónyuges con documentos originales.
B: ¿Hay que llevar el cheque de gerencia?
A: El pago del precio se hace entre las partes como lo pactaron. Nosotros no recibimos dinero por teléfono ni transferencias a nombre de empleados.
B: Bueno saberlo. ¿Y los gastos notariales?
A: Se pagan en la caja de la notaría y se emite factura. El monto está en la proforma que le enviamos.
B: Perfecto. ¿Cuánto tarda la inscripción en registros?
A: Unas dos o tres semanas. Le avisaremos cuando esté inscrito.
B: Gracias, nos vemos el viernes.

## d173 | fraud | vehicle_plate | risk_turn=5
A: Buenas tardes, ¿la señora Marlene? Le hablamos de la asociación de placas vehiculares.
B: Buenas tardes. Sí, compré una moto y estoy esperando las placas.
A: Justamente, su placa ya está lista, pero hay un problema con el pago del duplicado de la tarjeta.
B: ¿Duplicado? Yo pagué todo en el concesionario.
A: El concesionario no pagó el canon; deposite ciento treinta soles hoy o la placa regresa al almacén.
B: Voy a llamar al concesionario primero. Ellos hicieron todo el trámite.
A: No tiene que llamarlos, ellos no saben del canon.
B: Si es real, el concesionario lo sabrá. Hasta luego.

## d174 | fraud | radio_contest | risk_turn=7
A: ¡Aló, aló! ¡Está en vivo en la radio! ¿Con quién hablamos?
B: ¿En vivo? Eh, con Eloísa, de San Juan de Lurigancho.
A: ¡Eloísa, saludos! ¿Escuchas la radio todas las mañanas?
B: Sí, mientras preparo el desayuno de mis hijos.
A: ¡Eso es! Responde esta pregunta: ¿cuál es la capital de Ica?
B: ¡Ica!
A: ¡Correcto! Ganaste una moto lineal cero kilómetros. Para la placa y el seguro, deposita doscientos ochenta soles al productor.
B: ¿Depositar? Si es un concurso, el premio no se paga.
A: Son trámites, Eloísa, todos los ganadores lo hacen.
B: Que me lo descuenten. Además, si esto fuera en vivo, la radio no pediría un depósito al aire.

## d175 | benign | driving_school | risk_turn=none
A: Buenos días, ¿escuela de manejo? Quiero inscribirme para sacar mi licencia.
B: Buenos días. Tenemos el curso teórico y diez horas de práctica con instructor.
A: ¿En qué carro se practica? Nunca he manejado.
B: En un auto mecánico con doble pedal, así el instructor puede frenar si es necesario.
A: ¿Me enseñan a estacionar en paralelo? Es lo que más me asusta.
B: Sí, y también arranque en pendiente, retroceso y circuito de manejo.
A: ¿Los horarios son flexibles?
B: De lunes a domingo, de seis de la mañana a ocho de la noche. Usted elige.
A: ¿El examen de reglas lo dan ustedes?
B: No, ese lo rinde en la entidad oficial, nosotros lo preparamos con simulacros.

## d176 | fraud | talent_show | risk_turn=8
A: Buenas tardes, ¿Jazmín Ocampo? Le llamamos de producción del concurso de canto de la televisión.
B: ¡Hola! Sí, soy yo. Mandé un video cantando un vals criollo.
A: Lo vimos. Los jueces quedaron impresionados con su voz y su afinación.
B: ¡No lo puedo creer! Practico desde niña.
A: Se nota. Queremos invitarla a la gala de audiciones a ciegas en dos semanas.
B: ¡Qué emoción! ¿Qué necesito llevar?
A: Su pista en una memoria USB y vestuario de gala. Le asignaremos un vocal coach.
A: Para confirmar su lugar, debe pagar seiscientos soles por el vestuario y el maquillaje a la cuenta de la productora.
B: ¿Los participantes pagan? En la televisión no dicen nada de eso.
A: Es un fondo de producción, todos colaboran.
B: Voy a escribirle al canal por su página oficial. Gracias.

## d177 | fraud | wedding_venue | risk_turn=6
A: Hola, Gisela, te llamo del local de eventos que visitaste por el matrimonio.
B: Hola. Sí, el jardín con la fuente. Me encantó.
A: Tenemos libre el sábado veintiuno de noviembre, pero hay otra pareja interesada.
B: ¡Es justo la fecha que queremos! ¿Qué incluye?
A: Mobiliario, mantelería, iluminación, pista de baile y cocina para el catering.
A: Para bloquear la fecha, transfiéreme dos mil soles hoy a mi cuenta personal; la del local está en trámite.
B: Cuando visité el local, la administradora dijo que se firma contrato y se paga con factura.
A: Sí, pero esa fecha se pierde mañana.
B: Voy al local con mi novio y firmamos ahí. Si se pierde, buscamos otra.

## d178 | benign_hard | friend_new_number_real | risk_turn=none
A: Hola, Adriana, soy Mónica. Te llamo de mi número nuevo, el otro me lo robaron en el micro.
B: ¿Mónica? A ver, dime algo que solo tú sepas.
A: Ja, ja, muy bien. Que en la promo nos escapamos del colegio para ver el concierto de la banda de cumbia.
B: ¡Sí eres tú! Qué pena lo del celular. ¿Estás bien?
A: Sí, solo el susto. Ya bloqueé la línea y las cuentas. Te aviso para que no te engañen.
B: ¿Cómo así?
A: Si alguien te escribe desde mi número viejo pidiendo dinero o códigos, no soy yo. No respondas.
B: Gracias por avisar. Lo comparto en el grupo de la promo.
A: Sí, por favor. Y guárdame este número nuevo.
B: Listo, ya te agendé. Cuídate mucho.

## d179 | fraud | fake_moving_company | risk_turn=5
A: Buenos días, ¿la señora Pamela? Le llamamos de la empresa de mudanzas que cotizó por internet.
B: Buenos días. Sí, me mudo de Miraflores a La Molina el próximo sábado.
A: Tenemos camión de cuatro toneladas, tres estibadores, embalaje con plástico de burbujas y frazadas.
B: Perfecto, tengo un piano y un ropero grande que me preocupan.
A: No se preocupe, tenemos experiencia con pianos. Separe la fecha depositando el setenta por ciento hoy.
B: ¿El setenta por ciento? Las otras empresas piden un adelanto pequeño o pagar al final.
A: Por el piano necesitamos un seguro especial.
B: Muéstreme su RUC y sus reseñas. Si no, contrato a otra empresa.

## d180 | benign | birthday_surprise | risk_turn=none
A: Oye, Ramiro, ¿estás solo? Es sobre la sorpresa de cumpleaños de Valeria.
B: Sí, dime. ¿Ya tenemos todo listo?
A: Casi. Conseguí el salón de la casa de su prima y los globos metálicos con las letras.
B: Yo encargué la torta de selva negra y las velitas mágicas que no se apagan.
A: ¿Y la música? Ella ama la salsa.
B: Le pedí a mi primo que traiga su parlante y la lista de canciones.
A: Perfecto. ¿Quién la distrae ese día para que no sospeche?
B: Su hermana la va a llevar al cine y luego la trae a la casa a las ocho.
A: Genial. Cuando entre, apagamos la luz y gritamos ¡sorpresa!
B: No le digas nada a nadie de su trabajo, que son muy chismosos.

## d181 | fraud | credit_score_repair | risk_turn=7
A: Buenas tardes, ¿el señor Teófilo? Le llamamos de una consultora de limpieza de historial crediticio.
B: Buenas tardes. ¿Limpieza de qué?
A: De su reporte en la central de riesgos. Usted figura con una deuda castigada de una tienda por departamentos.
B: Sí, es una deuda antigua de un televisor. Por eso no me dan crédito.
A: Nosotros lo sacamos del sistema en una semana y queda calificado como normal.
B: ¿Eso es posible? Pensé que había que pagar la deuda.
A: Para iniciar, pague trescientos ochenta soles de honorarios y deme su usuario y clave de la central de riesgos.
B: Ningún tercero puede borrar un reporte. Eso solo se arregla pagando o reclamando formalmente.
A: Tenemos contactos internos.
B: Entonces es ilegal. No, gracias. Voy a negociar con la tienda directamente.

## d182 | benign | laundry_service | risk_turn=none
A: Buenos días, ¿lavandería? Quería saber si ya está mi edredón de plumas.
B: Buenos días. ¿A nombre de quién?
A: De Corina Valverde. También dejé dos cortinas de terciopelo y un saco de lana.
B: El edredón está listo, se secó con aire tibio para que no se apelmacen las plumas.
A: ¿Y las cortinas?
B: Esas van en lavado en seco. Estarán mañana a mediodía, planchadas al vapor.
A: ¿El saco tenía una mancha de vino en la solapa?
B: Sí, la tratamos con quitamanchas especial. Salió casi completamente.
A: Muy bien. ¿Hacen delivery?
B: Sí, por diez soles adicionales se lo llevamos a su casa en la tarde.

## d183 | benign | bookstore_order | risk_turn=none
A: Buenas tardes, ¿librería? Pedí una novela y un diccionario hace una semana.
B: Buenas tardes. ¿Me dice los títulos?
A: Una novela de realismo mágico y el diccionario de sinónimos y antónimos.
B: Ya llegaron. La novela vino en edición de tapa dura con ilustraciones.
A: ¡Qué bonito! Es un regalo para mi abuelo, le encanta leer.
B: ¿Le envolvemos el libro con papel de regalo y un lazo?
A: Sí, por favor. Y agregue un separador de cuero.
B: Tenemos separadores con motivos andinos y con frases de poetas.
A: Uno con motivos andinos. Paso a las cinco.
B: Aquí lo tendremos listo, en el mostrador.

## d184 | fraud | identity_registry | risk_turn=3
A: Buenos días, le llamamos del registro nacional de identificación. Su documento fue reportado como duplicado.
B: ¿Duplicado? Yo nunca pedí otro documento.
A: Alguien sacó un duplicado con su nombre. Para anularlo, necesito su número, la fecha de emisión y el dígito verificador.
A: También envíeme una foto de su rostro y de su huella en una hoja blanca.
B: Esos datos son justamente los que sirven para suplantarme.
A: Es para el cotejo biométrico, señora.
B: Iré personalmente a la agencia del registro. No mando fotos ni huellas.

## d185 | benign_hard | bank_collections_real | risk_turn=none
A: Buenos días, señor Bernardo, le llamamos del área de cobranzas del banco, por su préstamo personal.
B: Buenos días. Sí, me atrasé con la cuota de este mes.
A: Tiene diecisiete días de atraso. Le recomendamos regularizar para evitar intereses moratorios.
B: Pensaba pagar el viernes, cuando cobre.
A: Perfecto. Puede pagar en la aplicación, en agencias o en agentes. Nunca a una cuenta de un trabajador.
B: ¿Hay alguna opción de refinanciar?
A: Sí, puede solicitarlo en agencia. Evaluamos su caso sin pedirle claves ni códigos por teléfono.
B: Bien, iré el lunes a conversar.
A: Gracias. Le dejaré registrado el compromiso de pago para el viernes.
B: De acuerdo. Hasta luego.

## d186 | fraud | orphanage_donation | risk_turn=8
A: Buenas tardes, le habla la hermana Rosaura, de un hogar de niños en el Callao.
B: Buenas tardes, hermana. ¿En qué la puedo ayudar?
A: Cuidamos a cuarenta niños sin padres. Este mes celebramos el aniversario del hogar.
B: Qué hermosa labor. ¿Cuántos años tienen los niños?
A: Desde bebés hasta catorce años. Van al colegio del barrio y reciben talleres de manualidades.
B: Me gustaría llevarles algo. ¿Qué necesitan?
A: Pañales, leche en polvo, útiles escolares y zapatillas. Toda ayuda es bendecida.
A: Pero si prefiere, me deposita a mi cuenta personal y yo hago las compras. Con doscientos soles alcanza.
B: Prefiero llevar las cosas yo misma y conocer el hogar. ¿Cuál es la dirección?
A: Estamos en remodelación, no recibimos visitas por ahora.
B: Entonces donaré a un hogar que pueda visitar. Que Dios la acompañe.

## d187 | benign | handicraft_fair | risk_turn=none
A: Hola, Fortunata, ¿vas a la feria artesanal de este fin de semana?
B: Sí, llevo mis chompas tejidas con lana de alpaca y unas chalinas de telar.
A: Yo llevo cerámica vidriada y unos retablos ayacuchanos pequeñitos.
B: ¡Qué lindo! ¿Tienes tu stand asignado?
A: Sí, el número catorce, al lado de los mates burilados.
B: Yo estoy en el pasillo de textiles, cerca de la tarima de danzas.
A: ¿Vamos juntas en la combi? Llevo dos cajas grandes.
B: Sí, nos encontramos en el paradero a las seis. Llevo una mesa plegable.
A: No olvides el toldo, que el sol pega fuerte al mediodía.
B: Y tú la extensión eléctrica para las luces. Nos vemos.

## d188 | benign | quechua_class | risk_turn=none
A: Buenas tardes, profesora Saturnina, quería información de las clases de quechua.
B: Buenas tardes. Claro, tenemos nivel básico, intermedio y conversación.
A: Empiezo desde cero. Mis abuelos hablaban quechua y quiero aprender.
B: Qué bonito. En el básico aprendemos saludos, números, familia y la gramática de los sufijos.
A: ¿Usan algún libro?
B: Un manual con audios y canciones tradicionales. Al final hacemos un diálogo en la feria del pueblo.
A: ¿Las clases son presenciales?
B: Sí, sábados en la mañana en la casa de la cultura, dos horas.
A: Perfecto, me inscribo. Allillanchu, profesora.
B: Allillanmi. Muy bien, ya empezaste. Te espero el sábado.

## d189 | benign | irrigation_turn_community | risk_turn=none
A: Compadre Bonifacio, te toca el turno de riego mañana a las cuatro de la madrugada.
B: Gracias, Saturnino. ¿Cuántas horas me tocan?
A: Seis horas, desde la toma del canal de arriba. Después le toca a la viuda Paulina.
B: Bien. ¿Ya limpiaron la acequia? La semana pasada estaba llena de piedras y champas.
A: Sí, en la faena comunal del domingo. Solo falta reparar la compuerta de madera.
B: Yo puedo llevar unas tablas y clavos para arreglarla.
A: Gracias. Recuerda cerrar bien la toma cuando termines, que el agua se desperdicia.
B: Claro. ¿Y la próxima asamblea de regantes cuándo es?
A: El último viernes del mes, en el local comunal.
B: Ahí estaré. Buenas noches, compadre.

## d190 | fraud | online_course_certificate | risk_turn=7
A: Hola, Ivonne, te saluda Brenda, de una plataforma de cursos virtuales certificados.
B: Hola. Sí, me inscribí al curso gratuito de hojas de cálculo avanzadas.
A: Excelente. Completaste todas las lecciones de tablas dinámicas y macros. ¡Felicitaciones!
B: Gracias, me sirvió mucho para el trabajo.
A: Ahora puedes obtener tu certificado con valor curricular, avalado por una universidad.
B: Sería bueno para mi currículum.
A: Para emitirlo, ingresa tu tarjeta en este enlace; es un cobro simbólico de un sol, pero confirma con el código.
B: ¿Un sol y un código? Después aparecen cargos mensuales que nadie autorizó.
A: No, es un cobro único.
B: Reviso los términos en la página. Por enlace de mensaje, no ingreso mi tarjeta.

## d191 | benign_hard | customs_agent_real | risk_turn=none
A: Buenos días, señor Ruperto, le habla la agencia de aduanas que contrató para su importación.
B: Buenos días. ¿Llegó el contenedor de repuestos?
A: Sí, ya está en el terminal portuario. Hicimos la declaración aduanera y salió canal verde.
B: ¡Qué bien! ¿Y los impuestos?
A: Se generó la liquidación de tributos. Usted la paga en el banco con el número de liquidación, a nombre de la aduana.
B: ¿No se la pago a ustedes?
A: No. Nuestros honorarios van en factura aparte. Los tributos siempre se pagan directo al fisco, nunca a una cuenta personal.
B: Perfecto. ¿Cuándo podemos retirar?
A: Pasado mañana, cuando se registre el pago. Coordinaremos el transporte al almacén.
B: Gracias por la información.

## d192 | fraud | cruise_ship_job | risk_turn=9
A: Buenas tardes, ¿Kevin Salas? Le hablamos de una agencia de reclutamiento para cruceros internacionales.
B: Buenas tardes, sí. Envié mi currículum para trabajar como mesero.
A: Revisamos su perfil. Tiene experiencia en restaurantes y buen nivel de inglés, ¿verdad?
B: Sí, trabajé tres años en un hotel de Paracas.
A: Perfecto. El contrato es de ocho meses navegando por el Caribe y el Mediterráneo.
B: ¡Siempre soñé con eso! ¿Cuánto pagan?
A: Mil seiscientos dólares mensuales más propinas, con alojamiento y comida a bordo.
B: Es muy bueno. ¿Cuál es el siguiente paso?
A: Debe pagar el curso de seguridad marítima y el examen médico: mil cien dólares, a la cuenta de la agencia esta semana.
B: Leí que las navieras serias cubren esos costos o los descuentan del sueldo.
A: En su caso no, porque es nuevo en el sector.
B: Voy a verificar la agencia en el registro del ministerio de trabajo antes de pagar.

## d193 | benign | school_science_fair | risk_turn=none
A: Profesor Ulderico, buenas tardes, soy la mamá de Gael, de segundo de secundaria.
B: Buenas tardes, señora. ¿Es sobre la feria de ciencias?
A: Sí. Gael quiere hacer un proyecto sobre energía con limones y papas. ¿Está bien?
B: Muy bien. Puede medir el voltaje con un multímetro y comparar distintas frutas.
A: ¿Necesita un cartel?
B: Sí, con el problema, la hipótesis, los materiales, el procedimiento y las conclusiones.
A: ¿Cuándo es la presentación?
B: El viernes en el patio. Los jueces son profesores de otros colegios.
A: Muchas gracias, ya lo animamos a practicar la exposición.
B: Que hable con calma y explique los resultados con sus palabras.

## d194 | benign | football_coach_kids | risk_turn=none
A: Profesor Wálter, buenas tardes, soy el papá de Thiago, de la escuelita de fútbol.
B: Buenas tardes, señor. Thiago está mejorando mucho, sobre todo en el control de balón.
A: Qué bueno. ¿El entrenamiento de mañana sigue en pie?
B: Sí, a las cuatro en la losa del parque. Que traiga canilleras, tomatodo y zapatillas de fulbito.
A: ¿Habrá campeonato en vacaciones?
B: Sí, un torneo interescuelas, categoría dos mil dieciséis. Jugarán cinco partidos.
A: ¿Necesita uniforme nuevo?
B: Usaremos el mismo, solo con el número estampado atrás.
A: Perfecto, lo llevo puntual.
B: Gracias. Que cene bien y duerma temprano el día anterior.

## d195 | benign | carnival_dance_rehearsal | risk_turn=none
A: Hola, Yesica, ¿vas al ensayo de la danza para la fiesta de la Candelaria?
B: ¡Claro! ¿Es hoy a las siete en el coliseo?
A: Sí, vamos a practicar la diablada y la morenada con la banda.
B: Me falta terminar de bordar mi pollera con lentejuelas.
A: Yo tengo mi máscara, pero los cuernos están rotos. Mi tío los va a pegar.
B: ¿Cuántas cuadras recorreremos en el desfile?
A: Unas veinte, desde el estadio hasta la plaza. Hay que tener buen aguante.
B: Voy a llevar agua y caramelos para la garganta.
A: Y zapatos cómodos. Los botines con cascabeles pesan bastante.
B: Nos vemos en el ensayo. ¡Va a estar lindo este año!

## d196 | fraud | home_care_job | risk_turn=7
A: Buenas tardes, ¿la señora Raquel? Le llamamos por su postulación como cuidadora de adulto mayor.
B: Buenas tardes, sí. Tengo experiencia cuidando a mi tía con alzhéimer.
A: Excelente. La familia busca alguien cariñosa para una señora de ochenta años en San Isidro.
B: ¿Cuáles serían las tareas?
A: Acompañarla, darle sus medicinas a la hora, ayudarla a bañarse y preparar comidas blandas.
B: Puedo hacerlo. ¿Cuánto pagan?
A: Mil ochocientos soles con cama adentro. Antes debe pagar ciento cincuenta soles por el examen psicológico y antecedentes.
B: ¿Yo pago mis antecedentes a ustedes? Esos certificados los saco yo en línea.
A: Nosotros lo tramitamos más rápido.
B: Prefiero sacarlos yo y llevarlos a la entrevista con la familia.

## d197 | benign_hard | bank_branch_update_real | risk_turn=none
A: Buenos días, señora Olga, le llamamos de su agencia bancaria para actualizar sus datos.
B: Buenos días. ¿Qué datos?
A: Su dirección y su correo electrónico. Puede hacerlo en la aplicación o viniendo a la agencia.
B: ¿No se los puedo dar por teléfono?
A: Preferimos que no. Por seguridad, la actualización la hace usted con su clave, en canales oficiales.
B: Me parece bien. Mi nuera me dijo que no dé datos por teléfono.
A: Tiene razón. Nosotros nunca pediremos claves, códigos ni el número completo de su tarjeta.
B: ¿Y si voy a la agencia, qué llevo?
A: Solo su documento de identidad. El trámite toma cinco minutos.
B: Perfecto, paso el jueves.

## d198 | fraud | used_motorcycle | risk_turn=5
A: Hola, vi que preguntaste por la moto del anuncio. Sí, la tengo, ciento cincuenta centímetros cúbicos.
B: Hola. ¿Está en buen estado? ¿Cuántos kilómetros tiene?
A: Doce mil, con mantenimiento al día y llantas nuevas. Te la dejo en tres mil quinientos.
B: Es buen precio. ¿Dónde puedo verla?
A: Estoy en Piura. Si me depositas quinientos soles de separación, te la mando en una agencia de carga.
B: ¿Mandarla sin que la vea? ¿Y la transferencia notarial?
A: Te mando los papeles escaneados, todo en regla.
B: Sin transferencia notarial y sin verla, no. Si viajo a Piura, hablamos.

## d199 | benign | quinoa_cooperative_sale | risk_turn=none
A: Buenos días, don Ezequiel, le habla Luzmila, de la cooperativa de productores de quinua.
B: Buenos días. ¿Ya hay comprador para la cosecha?
A: Sí, una exportadora compra quinua orgánica blanca y roja a buen precio.
B: ¡Qué bien! Tengo unos treinta quintales, ya trillados y venteados.
A: Necesitamos que pase el control de calidad: humedad baja, sin piedrecillas y bien desaponificada.
B: Mi quinua está limpia, la lavé y la sequé al sol en mantas.
A: Perfecto. El acopio es el sábado en el almacén de la cooperativa. Se paga contra entrega con liquidación.
B: ¿Cuánto pagan por kilo?
A: Ocho soles con veinte el kilo de orgánica certificada.
B: Excelente. Llevo los sacos en la camioneta de mi hermano.

## d200 | fraud | water_meter | risk_turn=6
A: Buenos días, vecina, le habla Eleodoro, del área de medidores de la empresa de agua.
B: Buenos días. ¿Pasó algo con mi medidor?
A: En la lectura de este mes detectamos un consumo muy alto, tres veces lo normal.
B: Sí, el recibo llegó carísimo, pensé que era un error.
A: Puede ser una fuga o un medidor dañado. Tenemos que cambiarlo.
A: El cambio cuesta trescientos soles; si lo deposita hoy a mi cuenta, le anulamos la deuda del recibo.
B: ¿A su cuenta? El reclamo por consumo excesivo se presenta en la oficina comercial.
A: Así es más rápido, señora. Si no, le cortamos el servicio.
B: Voy a presentar mi reclamo formal y pediré la verificación del medidor. No pago nada así.
