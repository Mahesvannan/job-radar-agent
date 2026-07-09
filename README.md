                 Candidate Profile
                        |
                        v
              +----------------+
              | Search Agent   |
              +----------------+
                        |
                        |
        Generate targeted search queries
        Example:
        - Senior Java Backend Engineer Berlin
        - Spring Boot Microservices Germany
        - AI Engineer Berlin LLM
                        |
                        v
              +----------------+
              | Search Engine  |
              | Agent          |
              +----------------+
                        |
                        |
        Collect candidate URLs
        (LinkedIn, Greenhouse, Lever,
         company career pages)
                        |
                        v
              +----------------+
              | URL Filter     |
              +----------------+
                        |
                        |
        Remove:
        - duplicate URLs
        - irrelevant pages
        - expired jobs
                        |
                        v
              +----------------------+
              | Bright Data Client    |
              | Web Unlocker / MCP    |
              +----------------------+
                        |
                        |
              Fetch job page content
                        |
                        v
              +----------------------+
              | Job Extraction Agent |
              +----------------------+
                        |
                        |
        Extract:
        - Company
        - Title
        - Location
        - Skills
        - Experience
        - Salary
        - Visa information
                        |
                        v
              +----------------+
              | Job Ranker     |
              +----------------+
                        |
                        |
        Score:
        - Role match
        - Skills match
        - Location match
        - Seniority match
        - Visa suitability
        - Source quality
                        |
                        v
              +----------------+
              | Job Database   |
              +----------------+
                        |
                        |
              Store normalized jobs
                        |
                        v
              +----------------+
              | Analysis Agent |
              +----------------+
                        |
                        |
        Generate:
        - Top matching jobs
        - Skill trends
        - Companies hiring
        - Application priority
                        |
                        v
              +----------------+
              | Notification   |
              | Agent          |
              +----------------+
                        |
                        |
        Email / Telegram / Dashboard