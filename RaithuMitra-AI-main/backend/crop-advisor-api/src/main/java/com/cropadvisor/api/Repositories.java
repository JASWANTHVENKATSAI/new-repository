package com.cropadvisor.api;

import java.util.*;
import org.springframework.data.jpa.repository.JpaRepository;

interface UserRepository extends JpaRepository<AppUser, Long> { Optional<AppUser> findByEmail(String email); }
interface FarmRepository extends JpaRepository<Farm, Long> { List<Farm> findByUserIdOrderByCreatedAtDesc(Long userId); }
interface RecommendationRepository extends JpaRepository<Recommendation, Long> { List<Recommendation> findByUserIdOrderByCreatedAtDesc(Long userId); }
interface ScenarioRepository extends JpaRepository<Scenario, Long> { List<Scenario> findByUserIdOrderByCreatedAtDesc(Long userId); }
