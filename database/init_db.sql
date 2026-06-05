-- ============================================================
--  SCORED v2 — Red social con TMDB + Spotify
--  Ejecutar: mysql -u root -p < database/init_db.sql
-- ============================================================

CREATE DATABASE IF NOT EXISTS scored_db
  CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE scored_db;

CREATE TABLE IF NOT EXISTS users (
    id               INT          NOT NULL AUTO_INCREMENT,
    username         VARCHAR(50)  NOT NULL,
    email            VARCHAR(120) NOT NULL,
    hashed_password  VARCHAR(255) NOT NULL,
    is_active        TINYINT(1)   NOT NULL DEFAULT 1,
    bio              VARCHAR(300) NULL,
    avatar_url       VARCHAR(500) NULL,
    created_at       DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    UNIQUE KEY uq_email    (email),
    UNIQUE KEY uq_username (username)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS titles (
    id            INT     NOT NULL AUTO_INCREMENT,
    user_id       INT     NOT NULL,
    tmdb_id       INT     NOT NULL,
    tmdb_type     VARCHAR(10) NOT NULL DEFAULT 'movie',
    personal_note TEXT    NULL,
    mood          ENUM('euforia','nostalgia','tristeza','reflexion',
                       'adrenalina','calma','confusion','inspiracion') NULL,
    score         FLOAT   NULL COMMENT '0.5 a 5.0 estrellas',
    created_at    DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at    DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    UNIQUE KEY uq_user_tmdb (user_id, tmdb_id),
    INDEX idx_titles_user (user_id),
    INDEX idx_titles_tmdb (tmdb_id),
    CONSTRAINT fk_titles_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS tracks (
    id                INT          NOT NULL AUTO_INCREMENT,
    title_id          INT          NOT NULL,
    user_id           INT          NOT NULL,
    song_name         VARCHAR(200) NOT NULL,
    artist            VARCHAR(150) NOT NULL,
    scene_description TEXT         NOT NULL,
    album             VARCHAR(200) NULL,
    spotify_id        VARCHAR(50)  NULL,
    cover_url         VARCHAR(500) NULL,
    preview_url       VARCHAR(500) NULL,
    position          INT          NOT NULL DEFAULT 0,
    created_at        DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at        DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    INDEX idx_tracks_title (title_id),
    INDEX idx_tracks_user  (user_id),
    CONSTRAINT fk_tracks_title FOREIGN KEY (title_id) REFERENCES titles(id) ON DELETE CASCADE,
    CONSTRAINT fk_tracks_user  FOREIGN KEY (user_id)  REFERENCES users(id)  ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS collections (
    id          INT          NOT NULL AUTO_INCREMENT,
    user_id     INT          NOT NULL,
    name        VARCHAR(150) NOT NULL,
    description TEXT         NULL,
    cover_color VARCHAR(7)   NOT NULL DEFAULT '#1a1a2e',
    created_at  DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at  DATETIME     NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    INDEX idx_collections_user (user_id),
    CONSTRAINT fk_collections_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS collection_titles (
    id            INT NOT NULL AUTO_INCREMENT,
    collection_id INT NOT NULL,
    title_id      INT NOT NULL,
    PRIMARY KEY (id),
    UNIQUE KEY uq_col_title (collection_id, title_id),
    CONSTRAINT fk_ct_col   FOREIGN KEY (collection_id) REFERENCES collections(id) ON DELETE CASCADE,
    CONSTRAINT fk_ct_title FOREIGN KEY (title_id)      REFERENCES titles(id)      ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS likes (
    id         INT NOT NULL AUTO_INCREMENT,
    user_id    INT NOT NULL,
    track_id   INT NOT NULL,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    UNIQUE KEY uq_user_track_like (user_id, track_id),
    INDEX idx_likes_track (track_id),
    CONSTRAINT fk_likes_user  FOREIGN KEY (user_id)  REFERENCES users(id)  ON DELETE CASCADE,
    CONSTRAINT fk_likes_track FOREIGN KEY (track_id) REFERENCES tracks(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

CREATE TABLE IF NOT EXISTS activity_feed (
    id          INT         NOT NULL AUTO_INCREMENT,
    user_id     INT         NOT NULL,
    title_id    INT         NOT NULL,
    track_id    INT         NULL,
    action_type VARCHAR(30) NOT NULL,
    created_at  DATETIME    NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    INDEX idx_activity_created (created_at),
    INDEX idx_activity_user    (user_id),
    CONSTRAINT fk_activity_user  FOREIGN KEY (user_id)  REFERENCES users(id)  ON DELETE CASCADE,
    CONSTRAINT fk_activity_title FOREIGN KEY (title_id) REFERENCES titles(id) ON DELETE CASCADE,
    CONSTRAINT fk_activity_track FOREIGN KEY (track_id) REFERENCES tracks(id) ON DELETE SET NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- Seed (password: scored123)
INSERT IGNORE INTO users (username, email, hashed_password, bio) VALUES
  ('testuser', 'test@scored.app',
   '$2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36WQoeG6Lruj3vjPGga31lW',
   'Construyendo soundtracks desde 2024.');

SELECT 'scored_db v2 creada exitosamente.' AS resultado;
