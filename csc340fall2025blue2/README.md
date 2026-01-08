# Donation Tracker Web App

## Description

An in-depth paragraph about your project and overview of use.

## Getting Started

### Dependencies

* Node.js
* MySQL Database
* IDE of your choice or VS Code
* Web Browser

### Installation

How to install:
* Clone the repository.
* NPM install will have to be run in the root directory of the frontend and backend of the project.
```
npm install
```
* Database needs to be created and seeded with the following files:
  * generateDB.sql
  * MOCK_DATA.csv (for testing)
* Next.js application needs to be built
```
next build 
```

### Configurations

The API needs a .development.env file with the following:
```
NODE_ENV=development
DB_HOST=ip_address
DB_USER=username
DB_PASSWORD=password
DB_NAME=database_name
NODE_PORT=port_number
```

### Executing program

How to run the program

* API
```
npm start
```
* Next.js Application

``` 
next dev (for development)

next start
```
* Open https://localhost:3000 in browser

## Swagger API Documentation


```
https://localhost:3010/api-docs
```

## Authors
* [David Begg](mailto:david.begg@betheluniversity.edu)   
* [Mathew Lloyd](mailto:mathew.lloyd@betheluniversity.edu)
* [Blake Wehlage](mailto:blake.wehlage@betheluniversity.edu)
* [Elizabeth Williams](mailto:elizabeth.williams.2@betheluniversity.edu)

## Version History

* 0.1
    * Initial Release

## License

This project is licensed under the GNU GPL License - see the LICENSE.md file for details
