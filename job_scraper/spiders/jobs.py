import scrapy


class JobsSpider(scrapy.Spider):
    name = "jobs"

    def start_requests(self):
        roles = [
            "software+developer",
            "frontend+developer",
            "backend+developer",
            "full+stack+developer",
            "data+analyst"
        ]

        cities = [
            "Mumbai", "Bangalore", "Delhi", "Hyderabad",
            "Chennai", "Pune", "Noida", "Gurgaon"
        ]

        #  pagination using start param (NO LIMIT ISSUE)
        for role in roles:
            for city in cities:
                for start in range(0, 100, 10):  # 10 pages per search
                    url = f"https://in.indeed.com/jobs?q={role}&l={city}&start={start}"
                    yield scrapy.Request(url, callback=self.parse)

    def parse(self, response):
        jobs = response.css("div.job_seen_beacon")

        for job in jobs:
            yield {
                "title": job.css("h2 span::text").get(default="").strip(),

                "company": job.css("span[data-testid='company-name']::text")
                              .get(default="").strip(),

                "location": job.css("div[data-testid='text-location']::text")
                               .get(default="").strip(),

                "salary": "".join(job.css("span::text").re(r"₹.*")),

                "summary": " ".join(job.css("li::text").getall()).strip(),

                "job_url": response.urljoin(
                    job.css("h2 a::attr(href)").get()
                )
            }