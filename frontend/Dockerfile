FROM node:20.18.0-alpine3.20
WORKDIR /app
COPY package*.json ./
COPY iag_ca_cert_chain.pem ./
# RUN npm config set cafile ./iag_ca_cert_chain.pem
# RUN npm config set registry https://nexus3.auiag.corp/repos/repository/iag-npm-all
# RUN npm install -g npm@10.9.0
RUN yarn config set registry https://nexus3.auiag.corp/repos/repository/iag-npm-all
RUN yarn config set cafile ./iag_ca_cert_chain.pem
RUN yarn install
COPY . .
RUN npm run build
EXPOSE 3000
CMD ["npm", "start"]
