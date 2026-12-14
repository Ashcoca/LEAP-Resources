# LEAP-Resources
Resources for the LEAP cohort

## EXERCISES

- [Demo App for Deploying](https://github.com/edwarddim/book-manager/)
- [Deploying Guide](./Sprint10-AWS/AWS%20Content.md)

**Enrichment**

-[AWS Skill Builder (games)](https://aws.amazon.com/training/digital/immersive-learning/)


## Video Editing Tools (for Demos)
- [Open Screen](https://getopenscreen.com/) -- Must be installed on company Laptop, cannot screen record inside Neueda VM


#### Completed
- [SQL Injection and DB Security](https://01e5b9k72q-8765.hosted.obvious.ai/)
- [Angular Testing Demo and Exercise](https://github.com/Ashcoca/angular-testing-playwright)
- [RBAC Exercise](https://github.com/Ashcoca/RBAC-Exercise)
- [Pokemon EDA](https://github.com/Ashcoca/LEAP-Resources/tree/main/Sprint7-Python/pokemon-EDA)

## SonarQube
- [Leap Sonar Demo App](https://github.com/Ashcoca/leap-sonar-demo)

## Kafka
- [Kafka Visualization](https://softwaremill.com/kafka-visualisation/)
- [Run the Exchange Group Activity](./Sprint8-Kafka/Run-the-exchange.md)
- [Kafka Machine](https://www.conduktor.io/kafka-machine)
- [Kafka Is Fun](https://kafkaisfun.dev/simulate)
- 
## Reading
- [https://javujavichi.medium.com/what-is-domain-centric-architecture-e030e609c401](https://javujavichi.medium.com/what-is-domain-centric-architecture-e030e609c401)

### Books
- [The Phoenix Project](https://www.amazon.com/clp/0988262592) - Maybe the best book ever written on DevOps, IT and the complexities of working on a large,  messy project as well as dealing with extreme scope creep. Told like a story and very engaging. Something to keep on your radar and read a few years into your career. You might also check out [The Unicorn Project](https://www.amazon.com/Unicorn-Project-Developers-Disruption-Thriving-ebook/dp/B082XJPDBB), which is more about a startup and greenfield project, but I expect that the Phoenix Project will resonate more as you get further and further into your careers.


## Git

- [Git Cheat Sheet](https://devopscycle.com/images/cheat-sheets/git/the-ultimate-git-cheat-sheet.png)
- [Learn Git branching](https://learngitbranching.js.org/?locale=en_US)

## SQL

- [Basic SQL Cheat Sheet](https://github.com/Nierowheezy/sql-cheatsheet/blob/main/basic-sql-cheatsheet.md)
- [Advanced SQL Cheat Sheet](https://github.com/Nierowheezy/sql-cheatsheet/blob/main/advanced-sql-cheatsheet.md)
- **[https://erdplus.com/](https://erdplus.com/)** - For designing Entity Relationship Diagrams

## Docker

- [Docker Cheat Sheet](https://docs.docker.com/get-started/docker_cheatsheet.pdf)
- [Docker Curriculum](https://docker-curriculum.com/) - Learn Docker by building real apps.

## Java

- [MOOC - One of the best resources for learning Java](https://java-programming.mooc.fi/)
- [Hyperskill - Made by IntelliJ, freemium model](https://hyperskill.org/)
- [Telusco Youtube Series on Java](https://www.youtube.com/watch?v=q6z_UCBM5Ek)
- [Animals.java from Ed's Exercise](https://github.com/Ashcoca/LEAP-Resources/blob/main/Java/Animals.java)


## Spring
- [LeetJourney Youtube - ](https://www.youtube.com/@leetjourney)
- [Marco Behler Spring Framework Guide](https://www.marcobehler.com/guides/spring-framework)

## Fauxnance API

API URL: https://api.fauxnance.neueda.com

- [Fauxnance Dashboard](https://console.fauxnance.neueda.com/)
- [Fauxnance Supported Instruments List](./Fauxnance/)
- [Fauxnance API Reference](https://api.fauxnance.neueda.com/v1/docs#description/introduction)

#### Query For Instruments
```bash
GET: /v1/symbols
```

**Example:**

```
curl -H "X-Api-Key: $FNX_API_KEY" "https://api.fauxnance.neueda.com/v1/symbols?market=US&limit=200"
```

**Query Params:**

`market`: `US`, `IN`, `FX`, `CRYPTO`

`type`: `equity`, `etf`, `fx`, `crypto`

`exchange`: exact match, for example `NSE` or `BSE`

`q`: symbol prefix, for example `AA`

`limit`: default `50`, max `200`

`cursor`: pass back the `cursor` from the previous response; keep going until it is `null`


## TDD
- [TDD FizzBuzz Exercise](https://github.com/Ashcoca/fizzbuzztdd/tree/main)


## Interviews and Product Design

- [What happens to the scooter when you build the bike?](https://uxdesign.cc/mvpdesign-831f38695f77)


## Redocyl

- [Redocyl OpenAPI](https://redocly.com/learn/openapi/learning-openapi)

```bash
npx @redocly/cli@latest lint <target>
npx --yes @redocly/cli build-docs <target.yaml> -o <output.html>
```
> Target.yaml is the yaml file you have with the open api spec --- and output.html is the name of the output file (you choose the name)

# Front End

## Angular

- [Angular.dev Tutorials](https://angular.dev/tutorials/)
- [Learn Signal Forms](https://angular.dev/tutorials/signal-forms)
- [Angular Docs](https://angular.dev/overview)

## CSS and UI

- [CSS-Tricks Flexbox](https://css-tricks.com/snippets/css/a-guide-to-flexbox/#css-flexbox-background)
- [Atomic Design](https://atomicdesign.bradfrost.com/chapter-2/)

### Color Palettes
- [Coolors](https://coolors.co/)
- [UI Color Palette](https://ui-color-palette.com/)


## Live Demo
- [Full, too long, Expense Tracker live demo](https://github.com/Ashcoca/angular-demo-leap)
- [Signals Demo](https://github.com/Ashcoca/signals-demo)
- [Angular Authenticated Flows (AuthGuard and JWT) Demo](https://github.com/Ashcoca/angular-auth-demo)



