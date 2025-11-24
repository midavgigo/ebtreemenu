CREATE TABLE EntryPoints(
    Id          SERIAL PRIMARY KEY UNIQUE,
    Name        VARCHAR(50)
);

CREATE TABLE Childs(
    ParentID    INTEGER REFERENCES EntryPoints (Id),
    ChildID     INTEGER REFERENCES EntryPoints (Id)
);

INSERT INTO EntryPoints VALUES (0, '');

CREATE OR REPLACE PROCEDURE AddEntryPoint(
    pPath       TEXT
)
AS $$
DECLARE  
    vParts       TEXT[];
    vParentId    INTEGER := 0;
    vCurId       INTEGER;
BEGIN
    SELECT ARRAY(
        SELECT * FROM regexp_split_to_table(pPath, '/') 
        WHERE regexp_split_to_table != ''
    ) INTO vParts;

    RAISE NOTICE 'parts: %', vParts;
    FOR i IN 1..array_length(vParts, 1)
    LOOP
        SELECT c.ChildID
        INTO vCurId
        FROM EntryPoints as ep
        INNER JOIN Childs as c
        ON ep.Name = vParts[i]
        AND ep.Id = c.ChildID
        AND c.ParentID = vParentId;
        RAISE NOTICE 'cur Id: %', vCurId;
        IF vCurId IS NULL THEN
            INSERT INTO EntryPoints (Name) 
            VALUES (vParts[i]) 
            RETURNING Id 
            INTO vCurId;

            INSERT INTO Childs VALUES(
                vParentId,
                vCurId
            );
        END IF;
        vParentId := vCurId;
    END LOOP;
END;
$$
LANGUAGE plpgsql;


CREATE OR REPLACE FUNCTION GetChilds(
    pPath       TEXT
)
RETURNS TABLE(
    Id      INTEGER,
    Name    VARCHAR(50)
) AS $$
DECLARE
    vCurId INTEGER := 0;
    vParts TEXT[];
BEGIN
    SELECT ARRAY(
        SELECT * FROM regexp_split_to_table(pPath, '/') 
        WHERE regexp_split_to_table != ''
    ) INTO vParts;
    IF array_length(vParts, 1) is NULL THEN
        RETURN QUERY
        SELECT ep.id, ep.name 
        FROM Childs as c
        INNER JOIN EntryPoints as ep
        ON ep.id = c.childId
        AND c.ParentID = 0;
        RETURN;
    END IF;
    RAISE NOTICE 'parts: %', vParts;
    FOR i IN 1..array_length(vParts, 1)
    LOOP
        SELECT ep.id 
        INTO vCurId
        FROM EntryPoints as ep
        INNER JOIN Childs as c
        ON c.childId = ep.id
            AND ep.name = vParts[i]
            AND c.ParentID = vCurId;
    END LOOP;
    RETURN QUERY
    SELECT ep.id, ep.name 
    FROM Childs as c
    INNER JOIN EntryPoints as ep
    ON ep.id = c.childId
    AND c.ParentID = vCurId;
END;
$$
LANGUAGE plpgsql;

CALL AddEntryPoint('/home/a/b/e');
CALL AddEntryPoint('/home/a/c');
CALL AddEntryPoint('/home/a/d');
CALL AddEntryPoint('/home/a/b/f');
CALL AddEntryPoint('/bin');
CALL AddEntryPoint('/dev');
CALL AddEntryPoint('/etc');