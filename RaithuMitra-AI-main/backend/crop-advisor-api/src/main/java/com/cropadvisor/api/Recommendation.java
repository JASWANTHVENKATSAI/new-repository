package com.cropadvisor.api;

import jakarta.persistence.*;
import java.time.Instant;

@Entity @Table(name = "recommendations")
public class Recommendation {
  @Id @GeneratedValue(strategy = GenerationType.IDENTITY) public Long id;
  @ManyToOne(optional = false) @JoinColumn(name = "user_id") public AppUser user;
  @ManyToOne @JoinColumn(name = "farm_id") public Farm farm;
  @Column(nullable = false, columnDefinition = "TEXT") public String requestJson;
  @Column(nullable = false, columnDefinition = "TEXT") public String resultJson;
  public String modelVersion;
  @Column(nullable = false) public Instant createdAt = Instant.now();
}
