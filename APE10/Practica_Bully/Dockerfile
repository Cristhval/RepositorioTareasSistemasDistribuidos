
FROM eclipse-temurin:17-jdk AS compilacion

WORKDIR /app

COPY src/main/java ./src

RUN mkdir -p out && javac -d out \
    src/miproyecto/practica_bully/Proceso.java \
    src/miproyecto/practica_bully/AlgoritmoBully.java \
    src/miproyecto/practica_bully/Main.java

FROM eclipse-temurin:17-jre

WORKDIR /app

COPY --from=compilacion /app/out ./out

ENTRYPOINT ["java", "-cp", "out", "miproyecto.practica_bully.Main"]
