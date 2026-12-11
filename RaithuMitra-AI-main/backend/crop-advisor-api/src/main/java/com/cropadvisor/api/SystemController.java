package com.cropadvisor.api;

import java.util.*;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.http.MediaType;
import org.springframework.web.bind.annotation.*;
import org.springframework.web.client.RestClient;

@RestController @RequestMapping("/api")
public class SystemController {
  private final RestClient ml;
  SystemController(@Value("${app.ml-service-url}") String url) { ml = RestClient.builder().baseUrl(url).build(); }
  @GetMapping("/health") Map<String,Object> health() { try { return Map.of("status", "ok", "api", "available", "ml", ml.get().uri("/health").retrieve().body(Map.class)); } catch (Exception e) { return Map.of("status", "degraded", "api", "available", "ml", "unavailable"); } }
  @GetMapping("/weather") Map<String,Object> weather(@RequestParam double latitude, @RequestParam double longitude) { try { Map response=RestClient.create("https://api.open-meteo.com").get().uri(uri -> uri.path("/v1/forecast").queryParam("latitude", latitude).queryParam("longitude", longitude).queryParam("current", "temperature_2m,relative_humidity_2m,precipitation").queryParam("daily", "precipitation_sum,temperature_2m_max,temperature_2m_min").queryParam("forecast_days", 7).build()).accept(MediaType.APPLICATION_JSON).retrieve().body(Map.class); return Map.of("status", "available", "source", "Open-Meteo", "fetchedAt", java.time.Instant.now(), "data", response); } catch (Exception e) { return Map.of("status", "unavailable", "message", "Weather provider could not be reached; no forecast is shown."); } }
}
