package com.cropadvisor.api;

import jakarta.persistence.*;
import java.time.Instant;

@Entity @Table(name = "farms")
public class Farm {
  @Id @GeneratedValue(strategy = GenerationType.IDENTITY) public Long id;
  @ManyToOne(optional = false) @JoinColumn(name = "user_id") public AppUser user;
  @Column(nullable = false) public String name;
  public String district;
  public Double latitude;
  public Double longitude;
  public Double areaAcres;
  public String irrigationType;
  @Column(nullable = false) public Instant createdAt = Instant.now();
}
