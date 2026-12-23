FROM postgres:latest

COPY ../secrets/postgres_password.secret /run/secrets/postgres_password.secret
COPY ../secrets/postgres_user.secret /run/secrets/postgres_user.secret

ENV POSTGRES_DB=ski

RUN export POSTGRES_PASSWORD=$(cat /run/secrets/postgres_password.secret)
RUN export POSTGRES_USER=$(cat /run/secrets/postgres_user.secret)

EXPOSE 5432

CMD ["postgres"]