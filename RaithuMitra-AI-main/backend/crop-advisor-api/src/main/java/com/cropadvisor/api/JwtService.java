package com.cropadvisor.api;

import io.jsonwebtoken.Jwts;
import io.jsonwebtoken.security.Keys;
import java.nio.charset.StandardCharsets;
import java.time.Instant;
import java.util.Date;
import javax.crypto.SecretKey;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.stereotype.Service;

@Service
public class JwtService {
  private final SecretKey key;
  private final long expirationMillis;
  public JwtService(@Value("${app.jwt-secret}") String secret, @Value("${app.jwt-expiration-hours}") long hours) {
    if (secret.getBytes(StandardCharsets.UTF_8).length < 32) throw new IllegalArgumentException("JWT_SECRET must be at least 32 bytes");
    this.key = Keys.hmacShaKeyFor(secret.getBytes(StandardCharsets.UTF_8));
    this.expirationMillis = hours * 3_600_000;
  }
  public String create(AppUser user) {
    Instant now = Instant.now();
    return Jwts.builder().subject(user.email).claim("role", user.role).issuedAt(Date.from(now)).expiration(Date.from(now.plusMillis(expirationMillis))).signWith(key).compact();
  }
  public String subject(String token) { return Jwts.parser().verifyWith(key).build().parseSignedClaims(token).getPayload().getSubject(); }
}
