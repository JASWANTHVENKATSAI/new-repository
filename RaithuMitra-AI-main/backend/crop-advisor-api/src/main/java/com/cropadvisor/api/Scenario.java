package com.cropadvisor.api;

import jakarta.persistence.*;
import java.time.Instant;

@Entity @Table(name = "scenarios")
public class Scenario {
  @Id @GeneratedValue(strategy = GenerationType.IDENTITY) public Long id;
  @ManyToOne(optional = false) @JoinColumn(name = "user_id") public AppUser user;
  @Column(nullable = false, length = 100) public String name;
  @Column(nullable = false, columnDefinition = "TEXT") public String inputJson;
  @Column(nullable = false, columnDefinition = "TEXT") public String resultJson;
  @Column(nullable = false) public Instant createdAt = Instant.now();
}
